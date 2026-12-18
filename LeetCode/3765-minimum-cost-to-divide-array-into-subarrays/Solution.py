class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        prefixNums = [0] * (n + 1)
        prefixCost = [0] * (n + 1)

        for i in range(n):
            prefixNums[i + 1] = prefixNums[i] + nums[i]
            prefixCost[i + 1] = prefixCost[i] + cost[i]

        dp = [float('inf')] * (n + 1)
        dp[n] = 0

        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                current = (
                    prefixNums[j + 1] * (prefixCost[j + 1] - prefixCost[i])
                    + k * (prefixCost[n] - prefixCost[i])
                    + dp[j + 1]
                )

                dp[i] = min(dp[i], current)

        return dp[0]