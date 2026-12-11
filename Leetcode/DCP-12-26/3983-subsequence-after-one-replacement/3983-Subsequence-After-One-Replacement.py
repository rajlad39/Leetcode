class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)

        pref = [n + 1] * (m + 1)
        pref[0] = 0
        p = 0
        for i in range(1, m + 1):
            target = s[i - 1]
            while p < n and t[p] != target:
                p += 1
            if p < n:
                p += 1
                pref[i] = p
            else:
                break

        if pref[m] <= n:
            return True

        suff = [-2] * (m + 1)
        suff[m] = n - 1
        q = n - 1
        for i in range(m - 1, -1, -1):
            target = s[i]
            while q >= 0 and t[q] != target:
                q -= 1
            if q >= 0:
                q -= 1
                suff[i] = q
            else:
                break

        for k in range(m):
            if pref[k] <= suff[k + 1]:
                return True

        return False