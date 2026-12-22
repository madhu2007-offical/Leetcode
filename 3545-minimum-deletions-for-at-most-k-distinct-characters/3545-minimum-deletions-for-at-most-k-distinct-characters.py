from collections import Counter

class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        # Count frequencies of each distinct character
        freqs = sorted(Counter(s).values())
        
        # If distinct characters <= k, no deletions needed
        if len(freqs) <= k:
            return 0
        
        # Delete all occurrences of the least frequent characters
        return sum(freqs[:len(freqs) - k])