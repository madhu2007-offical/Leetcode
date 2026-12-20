class Solution(object):
    def minOperations(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        n = len(s)
        z = s.count('0')
        if z == 0:
            return 0

        def ceil_div(a, b):
            return (a + b - 1) // b

        ans = float('inf')

        # Case 1: m is even (requires z to be even)
        if z % 2 == 0 and n > k:
            m = max(ceil_div(z, k), ceil_div(z, n - k))
            if m % 2 == 1:
                m += 1
            ans = min(ans, m)

        # Case 2: m is odd (requires k and z to have the same parity)
        if k % 2 == z % 2:
            if n == k:
                if z == n:
                    ans = min(ans, 1)
            else:
                m = max(ceil_div(z, k), ceil_div(n - z, n - k))
                if m % 2 == 0:
                    m += 1
                ans = min(ans, m)

        return ans if ans != float('inf') else -1