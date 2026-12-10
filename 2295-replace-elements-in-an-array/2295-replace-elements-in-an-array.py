class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        # Map each distinct number to its current index in nums
        pos = {num: i for i, num in enumerate(nums)}
        
        for old_val, new_val in operations:
            idx = pos[old_val]
            
            # Update the value in the array
            nums[idx] = new_val
            
            # Update the index mapping
            pos[new_val] = idx
            del pos[old_val]
            
        return nums