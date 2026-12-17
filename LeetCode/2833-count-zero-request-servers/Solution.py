from typing import List
from collections import defaultdict

class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:

        logs.sort(key=lambda a: a[1])

        sorted_queries = sorted(enumerate(queries), key=lambda a: a[1])

        freq = defaultdict(int)
        left = 0
        right = 0
        active = 0

        ans = [0] * len(queries)

        for idx, q in sorted_queries:

            start = q - x

            while right < len(logs) and logs[right][1] <= q:
                server = logs[right][0]

                if freq[server] == 0:
                    active += 1

                freq[server] += 1
                right += 1

            while left < right and logs[left][1] < start:
                server = logs[left][0]

                freq[server] -= 1

                if freq[server] == 0:
                    active -= 1

                left += 1

            ans[idx] = n - active

        return ans
        