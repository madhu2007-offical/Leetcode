class Solution(object):
    def minimumBuckets(self, hamsters):
        """
        :type hamsters: str
        :rtype: int
        """
        n = len(hamsters)
        buckets = 0
        i = 0
        
        while i < n:
            if hamsters[i] == 'H':
                # 1. Greedily try placing a bucket to the right (i + 1)
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    # Skip i + 1 (the bucket) and i + 2 (already fed if it's a hamster)
                    i += 3
                # 2. Otherwise, must place a bucket to the left (i - 1)
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets += 1
                    i += 1
                # 3. Trapped on both sides -> impossible
                else:
                    return -1
            else:
                i += 1
                
        return buckets