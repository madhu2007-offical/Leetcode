class Solution(object):
    def longestSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 2:
            return n

        # left[i]: length of non-decreasing subarray ending at i
        left = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # right[i]: length of non-decreasing subarray starting at i
        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        # Baseline: longest existing non-decreasing subarray
        ans = max(left)

        for i in range(n):
            # Case 1: Replace nums[i] to extend the subarray ending at i - 1
            if i > 0:
                ans = max(ans, left[i - 1] + 1)

            # Case 2: Replace nums[i] to extend the subarray starting at i + 1
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)

            # Case 3: Replace nums[i] to merge left and right subarrays
            if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left[i - 1] + 1 + right[i + 1])

        return ans