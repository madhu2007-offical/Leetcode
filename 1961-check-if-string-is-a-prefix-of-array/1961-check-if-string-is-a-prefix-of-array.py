class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        i = 0
        n = len(s)
        
        for w in words:
            if not s.startswith(w, i):
                return False
            i += len(w)
            if i == n:
                return True
                
        return False