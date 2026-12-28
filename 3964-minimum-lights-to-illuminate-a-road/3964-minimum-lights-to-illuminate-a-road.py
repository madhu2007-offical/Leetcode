class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        diff = [0] * (n + 1)
        
        # Step 1: Mark illuminated ranges using a difference array
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1
        
        # Step 2 & 3: Track active coverage and greedily add bulbs for gaps
        additional_bulbs = 0
        current_cover = 0
        i = 0
        
        while i < n:
            current_cover += diff[i]
            if current_cover == 0:
                # Place a new bulb at i + 1 to cover i, i + 1, and i + 2
                additional_bulbs += 1
                # Advance prefix sum properly before jumping to i + 3
                for k in range(1, 3):
                    if i + k < n:
                        current_cover += diff[i + k]
                i += 3
            else:
                i += 1
                
        return additional_bulbs