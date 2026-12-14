class Solution(object):
    def countPyramids(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        def count(matrix):
            m, n = len(matrix), len(matrix[0])
            dp = [row[:] for row in matrix]
            total = 0
            
            # Iterate from the second-to-last row up to the top
            for r in range(m - 2, -1, -1):
                for c in range(1, n - 1):
                    if dp[r][c] == 1 and dp[r + 1][c] > 0:
                        dp[r][c] = 1 + min(dp[r + 1][c - 1], dp[r + 1][c], dp[r + 1][c + 1])
                        total += dp[r][c] - 1
            return total

        return count(grid) + count(grid[::-1])