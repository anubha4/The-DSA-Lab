class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:

        from collections import defaultdict

        graph = defaultdict(list)
        degree = defaultdict(int)

        for a, b in pairs:
            graph[a].append(b)
            degree[a] += 1
            degree[b] -= 1

        start = pairs[0][0]

        for node in degree:
            if degree[node] == 1:
                start = node
                break

        stack = [start]
        path = []

        while stack:
            node = stack[-1]

            if graph[node]:
                next_node = graph[node].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())

        path.reverse()

        ans = []

        for i in range(len(path) - 1):
            ans.append([path[i], path[i + 1]])

        return ans
        