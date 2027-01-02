class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        first = second = -1
        
        for ch in s:
            if ch.isdigit():
                d = int(ch)
                if d > first:
                    second = first
                    first = d
                elif second < d < first:
                    second = d
                    
        return second