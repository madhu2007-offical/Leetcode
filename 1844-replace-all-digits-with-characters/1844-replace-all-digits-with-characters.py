class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        res = list(s)
        
        for i in range(1, len(res), 2):
            # Shift the previous character by the integer value of the current digit
            res[i] = chr(ord(res[i - 1]) + int(res[i]))
            
        return "".join(res)