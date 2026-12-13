class Solution:
    def longestGoodSubsequence(self, nums: List[int]) -> int:
        n = len(nums)

        prime = [True] * n
        prime[0] = False
        prime[1] = False

        for i in range(2, n):
            if prime[i]:
                for j in range(i * i, n, i):
                    prime[j] = False

        dp = [1] * n

        for i in range(n):
            for j in range(i):
                if prime[i - j]:
                    dp[i] = max(dp[i], dp[j] + 1)

        return max(dp)
        