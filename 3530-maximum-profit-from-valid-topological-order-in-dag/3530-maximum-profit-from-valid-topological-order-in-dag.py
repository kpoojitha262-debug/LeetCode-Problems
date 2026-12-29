class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        if not edges:
            return sum((i + 1) * s for i, s in enumerate(sorted(score)))

        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        full = 1 << n
        dp = [-1] * full
        dp[0] = 0

        for mask in range(full):
            cur = dp[mask]
            if cur == -1:
                continue
            pos = mask.bit_count() + 1
            for i in range(n):
                bit = 1 << i
                if not (mask & bit) and (mask & pre[i]) == pre[i]:
                    nmask = mask | bit
                    val = cur + pos * score[i]
                    if val > dp[nmask]:
                        dp[nmask] = val

        return dp[full - 1]