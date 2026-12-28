class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * n

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                diff[left] += 1

                if right + 1 < n:
                    diff[right + 1] -= 1

        running = 0
        cnt = 0
        ans = 0

        for x in diff:
            running += x

            if running == 0:
                cnt += 1
            else:
                ans += (cnt + 2) // 3
                cnt = 0

        ans += (cnt + 2) // 3

        return ans