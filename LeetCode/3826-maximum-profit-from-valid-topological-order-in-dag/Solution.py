class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:

        if not edges:
            return sum((i + 1) * x for i, x in enumerate(sorted(score)))

        need = [0] * n

        for u, v in edges:
            need[v] |= (1 << u)

        size = 1 << n
        dp = [-1] * size
        dp[0] = 0

        for mask in range(size):
            if dp[mask] == -1:
                continue

            pos = mask.bit_count() + 1
            remaining = (size - 1) ^ mask

            while remaining:
                bit = remaining & -remaining
                remaining -= bit

                i = bit.bit_length() - 1

                if (mask & need[i]) == need[i]:
                    newMask = mask | bit
                    profit = dp[mask] + score[i] * pos

                    dp[newMask] = max(dp[newMask], profit)

        return dp[-1]