class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 3:
            return n
            
        L = [2] * n
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                L[i] = L[i - 1] + 1
                
        R = [2] * n
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                R[i] = R[i + 1] + 1
                
        ans = max(max(L), max(R))
        
        for i in range(n):
            if i > 0:
                ans = max(ans, L[i - 1] + 1)
            if i < n - 1:
                ans = max(ans, R[i + 1] + 1)
                
            if 0 < i < n - 1 and (nums[i + 1] - nums[i - 1]) % 2 == 0:
                d = (nums[i + 1] - nums[i - 1]) // 2
                
                left_len = 1
                if i - 1 > 0 and nums[i - 1] - nums[i - 2] == d:
                    left_len = L[i - 1]
                    
                right_len = 1
                if i + 1 < n - 1 and nums[i + 2] - nums[i + 1] == d:
                    right_len = R[i + 1]
                    
                ans = max(ans, left_len + 1 + right_len)
                
        return ans