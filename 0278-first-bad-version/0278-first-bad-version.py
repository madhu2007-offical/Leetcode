class Solution(object):

  def firstBadVersion(self, n):
    """
        :type n: int
        :rtype: int
        """
    left, right = 1, n

    while left < right:
      mid = left + (right - left) // 2
      if isBadVersion(mid):
        right = mid  # mid might be the first bad version
      else:
        left = mid + 1  # first bad version must be after mid

    return left