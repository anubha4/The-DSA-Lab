class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:

        def count(dp):
            m = len(dp)
            n = len(dp[0])
            ans = 0

            for i in range(m - 2, -1, -1):
                for j in range(1, n - 1):

                    if dp[i][j] == 1:
                        dp[i][j] = min(
                            dp[i + 1][j - 1],
                            dp[i + 1][j],
                            dp[i + 1][j + 1]
                        ) + 1

                        ans += dp[i][j] - 1

            return ans

        downward = count([row[:] for row in grid])

        upward = count([row[:] for row in grid[::-1]])

        return downward + upward