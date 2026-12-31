class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        # If the first node of the first edge appears in the second edge, it's the center.
        if edges[0][0] in edges[1]:
            return edges[0][0]
        # Otherwise, the second node of the first edge must be the center.
        return edges[0][1]