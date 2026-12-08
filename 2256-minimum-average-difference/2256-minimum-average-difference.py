class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        total_sum = sum(nums)
        
        left_sum = 0
        min_diff = float('inf')
        best_index = 0
        
        for i, num in enumerate(nums):
            left_sum += num
            left_avg = left_sum // (i + 1)
            
            right_count = n - i - 1
            if right_count == 0:
                right_avg = 0
            else:
                right_avg = (total_sum - left_sum) // right_count
                
            diff = abs(left_avg - right_avg)
            
            if diff < min_diff:
                min_diff = diff
                best_index = i
                
        return best_index