class Solution(object):
    def findFarmland(self, land):
        """
        :type land: List[List[int]]
        :rtype: List[List[int]]
        """
        m, n = len(land), len(land[0])
        result = []
        
        for r1 in range(m):
            for c1 in range(n):
                if land[r1][c1] == 1:
                    # Find bottom-most row of this rectangle
                    r2 = r1
                    while r2 + 1 < m and land[r2 + 1][c1] == 1:
                        r2 += 1
                    
                    # Find right-most column of this rectangle
                    c2 = c1
                    while c2 + 1 < n and land[r1][c2 + 1] == 1:
                        c2 += 1
                    
                    # Mark all cells in this rectangle as visited
                    for r in range(r1, r2 + 1):
                        for c in range(c1, c2 + 1):
                            land[r][c] = 0
                            
                    result.append([r1, c1, r2, c2])
                    
        return result