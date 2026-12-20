class Solution(object):
    def getPermutation(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: str
        """
        numbers = [str(i) for i in range(1, n + 1)]
        
        # Precompute factorials: fact[i] = i!
        fact = [1] * n
        for i in range(1, n):
            fact[i] = fact[i - 1] * i
        
        k -= 1  # Convert to 0-indexed
        result = []
        
        for i in range(n - 1, -1, -1):
            idx = k // fact[i]
            k %= fact[i]
            result.append(numbers.pop(idx))
            
        return "".join(result)