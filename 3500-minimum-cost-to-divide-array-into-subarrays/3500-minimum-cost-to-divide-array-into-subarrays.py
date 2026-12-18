class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]

        INF = 10**30
        dp = [INF] * (n + 1)
        dp[n] = 0

        for l in range(n - 1, -1, -1):
            best = INF
            for r in range(l, n):
                cur = (
                    (pref_nums[r + 1] + k) * (pref_cost[r + 1] - pref_cost[l])
                    + k * (pref_cost[n] - pref_cost[r + 1])
                    + dp[r + 1]
                )
                if cur < best:
                    best = cur
            dp[l] = best

        return dp[0]