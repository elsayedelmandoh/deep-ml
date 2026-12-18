# --- cell 1 ---
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from scipy.optimize import linear_sum_assignment
from sklearn.cluster import KMeans


def _std(X):
    mu = X.mean(axis=0)
    sd = X.std(axis=0)
    sd = np.where(sd < 1e-9, 1.0, sd)
    return (X - mu) / sd


def _softmax(S):
    S = S - S.max(axis=1, keepdims=True)
    E = np.exp(S)
    return E / E.sum(axis=1, keepdims=True)


def _ridge_dual(F, rows, lab, y, C, lam):
    A = F[lab]
    Y = np.zeros((len(lab), C))
    Y[np.arange(len(lab)), y] = 1.0
    K = A @ A.T
    al = np.linalg.solve(K + lam * np.eye(len(lab)), Y)
    W = A.T @ al
    return F[rows] @ W, W


def _lp(Msp, lab, y, C, alpha, prior=None, iters=60):
    n = Msp.shape[0]
    if prior is None:
        Y = np.zeros((n, C))
        Y[lab, y] = 1.0
    else:
        Y = np.asarray(prior, dtype=np.float64)
    F = Y.copy()
    for _ in range(iters):
        F = alpha * (Msp @ F) + Y
    return np.asarray(F)


def _kmeans_assign(E, tr, yt, C, seed=0):
    km = KMeans(n_clusters=C, n_init=10, random_state=seed).fit(E)
    cl = km.labels_
    M = np.zeros((C, C))
    for i, t in enumerate(tr):
        M[cl[t], yt[i]] += 1
    r, c = linear_sum_assignment(-M)
    mapping = {rr: cc for rr, cc in zip(r, c)}
    out = np.zeros(len(cl), dtype=int)
    for i, x in enumerate(cl):
        out[i] = mapping.get(x, 0)
    return out


def _solve(A, X, train_idx, y_train, n_classes, verbose=False):
    C = int(n_classes)
    lab = np.asarray(train_idx).astype(int)
    y = np.asarray(y_train).astype(int)
    A = sp.csr_matrix(A, dtype=np.float64)
    X = np.asarray(X, dtype=np.float64)
    n = A.shape[0]
    allrows = np.arange(n)

    Z = _std(X)
    deg = np.asarray(A.sum(axis=1)).ravel()
    dinv = 1.0 / np.sqrt(np.maximum(deg, 1.0))
    Dinv = sp.diags(dinv)
    S = (Dinv @ A @ Dinv).tocsr()
    S2 = (S @ S).tocsr()

    one = np.ones((n, 1))
    mats = {}
    mats["feat"] = np.hstack([Z, one])
    mats["sm1"] = np.hstack([_std(np.asarray(S @ Z)), one])
    mats["sm2"] = np.hstack([_std(np.asarray(S2 @ Z)), one])
    ks = int(min(2 * C + 2, 14, n - 2))
    E = None
    if ks >= 2:
        try:
            vals, vecs = eigsh(S, k=ks, which="LM")
        except Exception:
            try:
                vals, vecs = eigsh(S, k=ks, which="LA")
            except Exception:
                vecs = None
        if vecs is not None:
            E = vecs / (np.linalg.norm(vecs, axis=1, keepdims=True) + 1e-12)
            mats["spec"] = np.hstack([E, one])
            mats["sf"] = np.hstack([E, Z, one])

    dscale = {k: max(1.0, mats[k].shape[1]) for k in mats}
    lams = [0.01, 0.1, 1.0]

    rng = np.random.default_rng(0)
    folds = 5
    nl = len(lab)
    fold_of = np.empty(nl, dtype=int)
    start = 0
    for c in range(C):
        idx = rng.permutation(np.flatnonzero(y == c))
        fold_of[start:start + len(idx)] = np.arange(len(idx)) % folds
        start += len(idx)

    cand = [(nm + "|" + str(l), nm, l) for nm in mats for l in lams]
    cand.append(("lp1", "lp1", None))
    cand.append(("lp2", "lp2", None))
    cand.append(("lpfeat", "lpfeat", None))
    if E is not None:
        cand.append(("km", "km", None))

    oof = {key: np.zeros((nl, C)) for key, _, _ in cand}
    for f in range(folds):
        hold = fold_of == f
        sub = np.flatnonzero(~hold)
        lab_tr = lab[sub]
        y_tr = y[sub]
        prior = None
        for key, name, lam in cand:
            if name in mats:
                sc, _ = _ridge_dual(mats[name], lab[hold], lab_tr, y_tr, C, lam * dscale[name])
            elif name == "lp1":
                sc = _lp(S, lab_tr, y_tr, C, 0.95)[lab[hold]]
            elif name == "lp2":
                sc = _lp(S2, lab_tr, y_tr, C, 0.95)[lab[hold]]
            elif name == "lpfeat":
                if prior is None:
                    sc0, _ = _ridge_dual(mats["feat"], allrows, lab_tr, y_tr, C, 1.0 * dscale["feat"])
                    prior = _softmax(sc0)
                sc = _lp(S, lab_tr, y_tr, C, 0.9, prior=prior)[lab[hold]]
            else:
                p = _kmeans_assign(E, lab_tr, y_tr, C)
                sc = np.eye(C)[p[lab[hold]]]
            oof[key][hold] = sc

    base = 1.0 / C
    accs = {k: float(np.mean(oof[k].argmax(axis=1) == y)) for k in oof}
    best = {}
    for key, name, lam in cand:
        if name not in best or accs[key] > accs[best[name]]:
            best[name] = key
    chosen = list(best.values())
    w = {k: max(0.0, accs[k] - base) ** 2 for k in chosen}
    tot = sum(w.values())
    if tot <= 0:
        w = {k: 1.0 for k in chosen}
        tot = float(len(chosen))

    lam_of = {k: l for k, _, l in cand}
    name_of = {k: nm for k, nm, _ in cand}
    P = np.zeros((n, C))
    prior = None
    for key in chosen:
        name = name_of[key]
        if name in mats:
            sc, _ = _ridge_dual(mats[name], allrows, lab, y, C, lam_of[key] * dscale[name])
        elif name == "lp1":
            sc = _lp(S, lab, y, C, 0.95)
        elif name == "lp2":
            sc = _lp(S2, lab, y, C, 0.95)
        elif name == "lpfeat":
            sc0, _ = _ridge_dual(mats["feat"], allrows, lab, y, C, 1.0 * dscale["feat"])
            sc = _lp(S, lab, y, C, 0.9, prior=_softmax(sc0))
        else:
            p = _kmeans_assign(E, lab, y, C)
            sc = np.eye(C)[p]
        P += (w[key] / tot) * _softmax(sc)
    out = P.argmax(axis=1)
    if verbose:
        return out, {k: round(accs[k], 3) for k in chosen}
    return out


def _nearest_centroid(X, train_idx, y_train, n_classes):
    C = int(n_classes)
    lab = np.asarray(train_idx).astype(int)
    y = np.asarray(y_train).astype(int)
    X = np.asarray(X, dtype=np.float64)
    Z = _std(X)
    mu = np.stack([Z[lab[y == c]].mean(axis=0) for c in range(C)])
    d2 = ((Z[:, None, :] - mu[None, :, :]) ** 2).sum(axis=2)
    return d2.argmin(axis=1)


def predict(A, X, train_idx, y_train, n_classes, verbose=False):
    try:
        if verbose:
            out, info = _solve(A, X, train_idx, y_train, n_classes, verbose=True)
        else:
            out = _solve(A, X, train_idx, y_train, n_classes)
    except Exception:
        out = _nearest_centroid(X, train_idx, y_train, n_classes)
        if verbose:
            return out, {}
    out = np.asarray(out).astype(np.int64).ravel()
    out = np.clip(out, 0, int(n_classes) - 1)
    if verbose:
        return out, info
    return out