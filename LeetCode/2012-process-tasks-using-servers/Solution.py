import heapq
from typing import List

class Solution:
    def assignTasks(self, servers: List[int], tasks: List[int]) -> List[int]:

        available = [(weight, i) for i, weight in enumerate(servers)]
        heapq.heapify(available)

        busy = []
        result = []

        time = 0

        for i, task in enumerate(tasks):

            time = max(time, i)

            if not available:
                time = busy[0][0]

            while busy and busy[0][0] <= time:
                end, weight, index = heapq.heappop(busy)
                heapq.heappush(available, (weight, index))

            weight, index = heapq.heappop(available)

            result.append(index)

            heapq.heappush(
                busy,
                (time + task, weight, index)
            )

        return result
        