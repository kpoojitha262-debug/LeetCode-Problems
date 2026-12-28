class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        ans = 0
        curr = 0
        covered_until = -1

        for i in range(n):
            curr += diff[i]
            if curr == 0 and i > covered_until:
                ans += 1
                covered_until = i + 2

        return ans