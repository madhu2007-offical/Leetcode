class Solution(object):
    def resilientSubarray(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a

        n = len(nums)
        ans = 1
        i = 0

        while i < n:
            r = nums[i] % k
            j = i
            # Find the maximal contiguous run with the same remainder modulo k
            while j < n and nums[j] % k == r:
                j += 1

            run_len = j - i
            step = k // gcd(r, k)

            # Largest L <= run_len such that (L - 1) is a multiple of step
            best_len = 1 + ((run_len - 1) // step) * step
            if best_len > ans:
                ans = best_len

            i = j

        return ans