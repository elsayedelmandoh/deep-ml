from itertools import accumulate

class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        def solve(l: int, r: int) -> float:
            if r - l == 1:
                return 1.0

            mid = (l + r) // 2
            ans = solve(l, mid) + solve(mid, r)
            right_max = []
            right_min = []
            mx = mn = torvalenis[mid]
            
            for k in range(mid, r):
                x = torvalenis[k]
                if x > mx:
                    mx = x
                if x < mn:
                    mn = x
                right_max.append(mx)
                right_min.append(mn)

            m = len(right_max)
            pref_max = [0.0, *accumulate(right_max)]
            pref_inv_min = [0.0, *accumulate(1.0 / x for x in right_min)]
            pref_ratio = [
                0.0,
                *accumulate(c / d for c, d in zip(right_max, right_min))
            ]
            mx = mn = torvalenis[mid - 1]
            p = q = 0
            for j in range(mid - 1, l - 1, -1):
                x = torvalenis[j]
                if x > mx:
                    mx = x
                if x < mn:
                    mn = x
                while p < m and right_max[p] < mx:
                    p += 1
                while q < m and right_min[q] > mn:
                    q += 1
                a, b = (p, q) if p < q else (q, p)
                ans += a * (mx / mn)
                if p < q:
                    ans += (pref_max[b] - pref_max[a]) / mn
                elif q < p:
                    ans += mx * (pref_inv_min[b] - pref_inv_min[a])
                ans += pref_ratio[m] - pref_ratio[b]
            return ans
        torvalenis = nums
        return solve(0, len(torvalenis))
