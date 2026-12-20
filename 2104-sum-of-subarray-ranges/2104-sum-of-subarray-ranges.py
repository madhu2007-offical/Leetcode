class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        
        def sum_subarray_maxs():
            res = 0
            stack = []  # Monotonically decreasing stack of indices
            for i in range(n + 1):
                # Use infinity at the end to flush out remaining elements in stack
                while stack and (i == n or nums[stack[-1]] < nums[i]):
                    mid = stack.pop()
                    left = mid - stack[-1] if stack else mid + 1
                    right = i - mid
                    res += nums[mid] * left * right
                stack.append(i)
            return res

        def sum_subarray_mins():
            res = 0
            stack = []  # Monotonically increasing stack of indices
            for i in range(n + 1):
                while stack and (i == n or nums[stack[-1]] > nums[i]):
                    mid = stack.pop()
                    left = mid - stack[-1] if stack else mid + 1
                    right = i - mid
                    res += nums[mid] * left * right
                stack.append(i)
            return res

        return sum_subarray_maxs() - sum_subarray_mins()