class Solution(object):
    def longestArithmetic(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 3:
            return n
        
        # left[i]: length of longest arithmetic subarray ending at i
        left = [2] * n
        left[0] = 1
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
                
        # right[i]: length of longest arithmetic subarray starting at i
        right = [2] * n
        right[n - 1] = 1
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
                
        ans = max(left)
        
        for i in range(n):
            # Option 1: Change nums[i] to extend the arithmetic subarray ending at i - 1
            if i > 0:
                ans = max(ans, left[i - 1] + 1)
                
            # Option 2: Change nums[i] to extend the arithmetic subarray starting at i + 1
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)
                
            # Option 3: Change nums[i] to bridge nums[i - 1] and nums[i + 1]
            if 0 < i < n - 1:
                diff = nums[i + 1] - nums[i - 1]
                if diff % 2 == 0:
                    d = diff // 2
                    
                    l_len = 1
                    if i - 2 >= 0 and nums[i - 1] - nums[i - 2] == d:
                        l_len = left[i - 1]
                        
                    r_len = 1
                    if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                        r_len = right[i + 1]
                        
                    ans = max(ans, l_len + 1 + r_len)
                    
        return ans