class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        last = {}  # stores the most recent index of each character
        total_appeal = 0
        
        for i, ch in enumerate(s):
            prev_idx = last.get(ch, -1)
            total_appeal += (i - prev_idx) * (n - i)
            last[ch] = i
            
        return total_appeal