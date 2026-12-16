from typing import List

class Fenwick:
    def __init__(self, n):
        self.n = n
        self.bit = [0] * (n + 1)

    def update(self, i, val):
        while i <= self.n:
            self.bit[i] += val
            i += i & -i

    def query(self, i):
        ans = 0
        while i > 0:
            ans += self.bit[i]
            i -= i & -i
        return ans

    def kth(self, k):
        idx = 0
        bit_mask = 1 << (self.n.bit_length() - 1)

        while bit_mask:
            nxt = idx + bit_mask
            if nxt <= self.n and self.bit[nxt] < k:
                idx = nxt
                k -= self.bit[nxt]
            bit_mask >>= 1

        return idx + 1


class Solution:
    def minOperations(self, nums: List[int], x: int, k: int) -> int:
        n = len(nums)

        vals = sorted(set(nums))
        m = len(vals)
        pos = {v: i + 1 for i, v in enumerate(vals)}

        count = Fenwick(m)
        sums = Fenwick(m)

        window_sum = 0

        for i in range(x):
            v = nums[i]
            p = pos[v]
            count.update(p, 1)
            sums.update(p, v)
            window_sum += v

        costs = []

        for i in range(n - x + 1):
            mid = count.kth((x + 1) // 2)
            median = vals[mid - 1]

            left_count = count.query(mid)
            left_sum = sums.query(mid)

            right_count = x - left_count
            right_sum = window_sum - left_sum

            cost = (
                median * left_count - left_sum
                + right_sum - median * right_count
            )

            costs.append(cost)

            if i + x < n:
                old = nums[i]
                new = nums[i + x]

                count.update(pos[old], -1)
                sums.update(pos[old], -old)

                count.update(pos[new], 1)
                sums.update(pos[new], new)

                window_sum += new - old

        INF = float('inf')
        prev = [0] * (n + 1)

        for j in range(1, k + 1):
            curr = [INF] * (n + 1)

            for i in range(n - 1, -1, -1):
                curr[i] = curr[i + 1]

                if i + x <= n:
                    curr[i] = min(
                        curr[i],
                        costs[i] + prev[i + x]
                    )

            prev = curr

        return prev[0]