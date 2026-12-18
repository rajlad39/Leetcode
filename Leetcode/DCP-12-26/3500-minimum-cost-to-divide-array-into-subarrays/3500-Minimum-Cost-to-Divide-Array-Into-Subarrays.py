
class Solution:
    def minimumCost(self, nums, cost, k):

        n = len(nums)

        prefix_nums = [0] * (n + 1)
        prefix_cost = [0] * (n + 1)

        for i in range(n):
            prefix_nums[i + 1] = prefix_nums[i] + nums[i]
            prefix_cost[i + 1] = prefix_cost[i] + cost[i]

        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        total_cost = prefix_cost[n]

        for r in range(1, n + 1):
            for l in range(1, r + 1):

                segment_cost = prefix_cost[r] - prefix_cost[l - 1]
                segment_sum = prefix_nums[r]

                extra = 0
                if l > 1:
                    extra = k * (total_cost - prefix_cost[l - 1])

                current = (
                    dp[l - 1]
                    + segment_sum * segment_cost
                    + extra
                )

                dp[r] = min(dp[r], current)

        return dp[n] + k * total_cost
