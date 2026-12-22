import re


def parse_program(text):
    """Read a GEMM-family .uir program and return its shapes and memory layout.

    Returns a dict with M, N, K, batch (0 = none), epi (bias + ReLU epilogue) and the element strides of the
    operands in their buffers: a = (batch, m, k) strides of A, b = (batch, k, n) strides of B, bias_n = stride of
    the bias along n. Slots: C = 0, A = 1, B = 2, bias = 3.
    """
    tok_re = re.compile(r"\(|\)|\[|\]|%[A-Za-z_]\w*|[A-Za-z_]\w*=[^\s()\[\]]+|-?\d+\.\d*(?:e-?\d+)?|-?\d+|[A-Za-z_]\w*|:")
    env = {}

    def contiguous(shape):
        st, acc = [], 1
        for s in reversed(shape):
            st.append(acc)
            acc *= s
        return list(reversed(st))

    def parse_expr(toks, i):
        t = toks[i]
        if t == "(":
            v, i = parse_expr(toks, i + 1)
            return v, i + 1
        if t == "[":
            j, out = i + 1, []
            while toks[j] != "]":
                out.append(int(toks[j]))
                j += 1
            return out, j + 1
        if t.startswith("%"):
            return env[t], i + 1
        if re.match(r"-?\d", t):
            return float(t), i + 1
        op, i, args, attrs = t, i + 1, [], {}
        while i < len(toks) and toks[i] not in (")",):
            if toks[i] == ":":
                i += 1
                continue
            if "=" in toks[i]:
                k, v = toks[i].split("=", 1)
                attrs[k] = v
                i += 1
                continue
            v, i = parse_expr(toks, i)
            args.append(v)
        return apply(op, args, attrs), i

    def apply(op, args, attrs):
        if op == "buffer":
            return {"kind": "view", "slot": int(attrs["slot"]), "shape": [int(args[0])], "strides": [1]}
        if op == "reshape":
            v, shape = args
            assert v["strides"] == contiguous(v["shape"]), "reshape of a non-contiguous view"
            return dict(v, shape=list(shape), strides=contiguous(shape))
        if op == "permute":
            v, order = args
            return dict(v, shape=[v["shape"][o] for o in order], strides=[v["strides"][o] for o in order])
        if op == "expand":
            v, shape = args
            return dict(v, shape=list(shape), strides=[st if s == n else 0 for s, n, st in
                                                       zip(v["shape"], shape, v["strides"])])
        return {"kind": op, "args": args, "attrs": attrs}

    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        name, rhs = [x.strip() for x in line.split("=", 1)]
        toks = tok_re.findall(rhs)
        env[name], _ = parse_expr(toks, 0)

    store = env["%result"]
    dst, val = store["args"]
    out_shape = dst["shape"]
    epi = val["kind"] == "max"
    red = val["args"][0]["args"][0] if epi else val
    ea, eb = red["args"][0]["args"]
    if ea["slot"] != 1:
        ea, eb = eb, ea
    batch = out_shape[0] if len(out_shape) == 3 else 0
    M, N, K = out_shape[-2], out_shape[-1], ea["shape"][0]
    sa, sb = ea["strides"], eb["strides"]
    a = (sa[1] if batch else 0, sa[-2], sa[0])
    b = (sb[1] if batch else 0, sb[0], sb[-1])
    bias_n = val["args"][0]["args"][1]["strides"][-1] if epi else 0
    return {"M": M, "N": N, "K": K, "batch": batch, "epi": epi, "a": a, "b": b, "bias_n": bias_n}


def c_header(g):
    """Shape and layout constants shared by every generated kernel."""
    (sab, sam, sak), (sbb, sbk, sbn) = g["a"], g["b"]
    return f"""#include <immintrin.h>
#include <stddef.h>
#include <string.h>
#define M_ {g['M']}
#define N_ {g['N']}
#define K_ {g['K']}
#define BT_ {max(g['batch'], 1)}
#define EPI {1 if g['epi'] else 0}
#define AT(b, i, k) A[(size_t)(b) * {sab} + (size_t)(i) * {sam} + (size_t)(k) * {sak}]
#define BT(b, k, j) B[(size_t)(b) * {sbb} + (size_t)(k) * {sbk} + (size_t)(j) * {sbn}]
#define BIAS(j) bias[(size_t)(j) * {g['bias_n'] or 1}]
"""


def codegen(program, bench):
    g = parse_program(program)
    return c_header(g) + """
void kernel(float **bufs) {
  float *C = bufs[0];
  const float *A = bufs[1];
  const float *B = bufs[2];
  const float *bias = EPI ? bufs[3] : 0;
  for (int b = 0; b < BT_; b++)
    for (int i = 0; i < M_; i++)
      for (int j = 0; j < N_; j++) {
        float s = 0.0f;
        for (int k = 0; k < K_; k++) s += AT(b, i, k) * BT(b, k, j);
        if (EPI) { s += BIAS(j); s = s > 0.0f ? s : 0.0f; }
        C[((size_t)b * M_ + i) * N_ + j] = s;
      }
}
"""


def codegen(program, bench):
    g = parse_program(program)
    header = c_header(g)
    header += "#define SBN_ %d\n" % g["b"][2]
    body = r'''
void kernel(float **bufs) {
    float *C = bufs[0];
    const float *A = bufs[1];
    const float *B = bufs[2];
    const float *bias = EPI ? bufs[3] : bufs[0];
    for (int b = 0; b < BT_; b++) {
        float *Cb = C + (size_t)b * M_ * N_;
        if (SBN_ == 1) {
            for (int i = 0; i < M_; i++) {
                float *crow = Cb + (size_t)i * N_;
                for (int j = 0; j < N_; j++) crow[j] = EPI ? BIAS(j) : 0.0f;
            }
            for (int ii = 0; ii < M_; ii += 32) {
                int imax = ii + 32 < M_ ? ii + 32 : M_;
                for (int kk = 0; kk < K_; kk += 32) {
                    int kmax = kk + 32 < K_ ? kk + 32 : K_;
                    for (int i = ii; i < imax; i++) {
                        float *crow = Cb + (size_t)i * N_;
                        for (int k = kk; k < kmax; k++) {
                            __m256 av = _mm256_set1_ps(AT(b, i, k));
                            const float *brow = &BT(b, k, 0);
                            int j = 0;
                            for (; j + 8 <= N_; j += 8) {
                                __m256 cv = _mm256_loadu_ps(crow + j);
                                __m256 bv = _mm256_loadu_ps(brow + j);
                                _mm256_storeu_ps(crow + j, _mm256_fmadd_ps(av, bv, cv));
                            }
                            float a = AT(b, i, k);
                            for (; j < N_; j++) crow[j] += a * brow[j];
                        }
                    }
                }
            }
            if (EPI) {
                for (int i = 0; i < M_; i++) {
                    float *crow = Cb + (size_t)i * N_;
                    int j = 0;
                    __m256 zero = _mm256_setzero_ps();
                    for (; j + 8 <= N_; j += 8)
                        _mm256_storeu_ps(crow + j, _mm256_max_ps(_mm256_loadu_ps(crow + j), zero));
                    for (; j < N_; j++) if (crow[j] < 0.0f) crow[j] = 0.0f;
                }
            }
        } else {
            for (int i = 0; i < M_; i++) {
                float *crow = Cb + (size_t)i * N_;
                for (int j = 0; j < N_; j++) {
                    __m256 s0 = _mm256_setzero_ps();
                    __m256 s1 = _mm256_setzero_ps();
                    __m256 s2 = _mm256_setzero_ps();
                    __m256 s3 = _mm256_setzero_ps();
                    int k = 0;
                    for (; k + 32 <= K_; k += 32) {
                        s0 = _mm256_fmadd_ps(_mm256_loadu_ps(&AT(b, i, k)), _mm256_loadu_ps(&BT(b, k, j)), s0);
                        s1 = _mm256_fmadd_ps(_mm256_loadu_ps(&AT(b, i, k + 8)), _mm256_loadu_ps(&BT(b, k + 8, j)), s1);
                        s2 = _mm256_fmadd_ps(_mm256_loadu_ps(&AT(b, i, k + 16)), _mm256_loadu_ps(&BT(b, k + 16, j)), s2);
                        s3 = _mm256_fmadd_ps(_mm256_loadu_ps(&AT(b, i, k + 24)), _mm256_loadu_ps(&BT(b, k + 24, j)), s3);
                    }
                    for (; k + 8 <= K_; k += 8)
                        s0 = _mm256_fmadd_ps(_mm256_loadu_ps(&AT(b, i, k)), _mm256_loadu_ps(&BT(b, k, j)), s0);
                    __m256 s = _mm256_add_ps(_mm256_add_ps(s0, s1), _mm256_add_ps(s2, s3));
                    __m128 lo = _mm256_castps256_ps128(s);
                    __m128 hi = _mm256_extractf128_ps(s, 1);
                    __m128 sum128 = _mm_add_ps(lo, hi);
                    sum128 = _mm_hadd_ps(sum128, sum128);
                    sum128 = _mm_hadd_ps(sum128, sum128);
                    float total = _mm_cvtss_f32(sum128);
                    for (; k < K_; k++) total += AT(b, i, k) * BT(b, k, j);
                    if (EPI) total += BIAS(j);
                    crow[j] = (EPI && total < 0.0f) ? 0.0f : total;
                }
            }
        }
    }
}
'''
    return header + body


_codegen_fast = codegen

def codegen(program, bench):
    g = parse_program(program)
    src = _codegen_fast(program, bench)
    src = src.replace("#define SBN_", "#define SAK_ %d\n#define SBN_" % g["a"][2], 1)
    src = src.replace("} else {\n            for (int i = 0; i < M_; i++) {", "} else if (SAK_ == 1) {\n            for (int i = 0; i < M_; i++) {", 1)
    scalar = r'''
        } else {
            for (int i = 0; i < M_; i++) {
                float *crow = Cb + (size_t)i * N_;
                for (int j = 0; j < N_; j++) crow[j] = EPI ? BIAS(j) : 0.0f;
                for (int k = 0; k < K_; k++) {
                    float a = AT(b, i, k);
                    for (int j = 0; j < N_; j++) crow[j] += a * BT(b, k, j);
                }
                if (EPI) for (int j = 0; j < N_; j++) if (crow[j] < 0.0f) crow[j] = 0.0f;
            }
'''
    head, sep, tail = src.rpartition("        }\n    }\n}")
    if sep:
        src = head + scalar + sep + tail
    return src
