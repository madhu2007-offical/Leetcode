class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        
        # Build prefix sums (1-indexed for convenience)
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]
            
        total_cost = pref_cost[n]
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        
        for i in range(1, n + 1):
            for j in range(i):
                subarray_cost = pref_nums[i] * (pref_cost[i] - pref_cost[j])
                k_contribution = k * (total_cost - pref_cost[j])
                dp[i] = min(dp[i], dp[j] + subarray_cost + k_contribution)
                
        return dp[n]