
class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        while x < 100:
            if x < 70:
                required = fastRate
            else:
                required = slowRate

            if t < required:
                break

            t -= required
            x += 1

        return x
