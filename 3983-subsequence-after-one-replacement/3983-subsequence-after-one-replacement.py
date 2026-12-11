class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        pref = [-1] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            pref[i] = j
            j += 1

        if n > 0 and pref[-1] != -1:
            return True

        suff = [m] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suff[i] = j
            j -= 1

        for i in range(n):
            left = pref[i - 1] if i > 0 else -1
            right = suff[i + 1] if i + 1 < n else m
            if left == -1 and i > 0:
                continue
            if right == m and i + 1 < n:
                continue
            if right - left >= 2:
                return True

        return False