from collections import Counter


class Solution(object):

  def kthDistinct(self, arr, k):
    """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
    counts = Counter(arr)

    for s in arr:
      if counts[s] == 1:
        k -= 1
        if k == 0:
          return s

    return ""