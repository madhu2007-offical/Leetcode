class Solution(object):
    def possiblyEquals(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        n, m = len(s1), len(s2)
        memo = {}

        def dfs(i, j, diff):
            # Base case: reached the end of both strings
            if i == n and j == m:
                return diff == 0
            
            state = (i, j, diff)
            if state in memo:
                return memo[state]
            
            # Helper to parse consecutive digits (at most 3)
            # 1. If s1[i] is a digit, try all possible numeric interpretations
            if i < n and s1[i].isdigit():
                val = 0
                for k in range(i, min(n, i + 3)):
                    if not s1[k].isdigit():
                        break
                    val = val * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + val):
                        memo[state] = True
                        return True
                memo[state] = False
                return False
            
            # 2. If s2[j] is a digit, try all possible numeric interpretations
            if j < m and s2[j].isdigit():
                val = 0
                for k in range(j, min(m, j + 3)):
                    if not s2[k].isdigit():
                        break
                    val = val * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - val):
                        memo[state] = True
                        return True
                memo[state] = False
                return False
            
            # 3. Neither current character is a digit (or at end of one string)
            if diff == 0:
                if i < n and j < m and s1[i] == s2[j]:
                    res = dfs(i + 1, j + 1, 0)
                else:
                    res = False
            elif diff > 0:
                # s1 is ahead; s2[j] is consumed by s1's wildcard count
                res = dfs(i, j + 1, diff - 1) if j < m else False
            else:
                # s2 is ahead; s1[i] is consumed by s2's wildcard count
                res = dfs(i + 1, j, diff + 1) if i < n else False
                
            memo[state] = res
            return res

        return dfs(0, 0, 0)