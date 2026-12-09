from collections import defaultdict

class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        """
        :type s: str
        :type sub: str
        :type mappings: List[List[str]]
        :rtype: bool
        """
        # Map each old character to a set of valid new characters
        allowed = defaultdict(set)
        for old_c, new_c in mappings:
            allowed[old_c].add(new_c)
            
        n, m = len(s), len(sub)
        
        # Try every possible starting index in s
        for i in range(n - m + 1):
            match = True
            for j in range(m):
                s_char = s[i + j]
                sub_char = sub[j]
                
                # If characters aren't identical and no direct mapping exists, abort early
                if s_char != sub_char and s_char not in allowed[sub_char]:
                    match = False
                    break
                    
            if match:
                return True
                
        return False