class Solution:
    def appealSum(self, s: str) -> int:
        ans = 0
        current = 0
        lastSeen = [-1] * 26

        for i, c in enumerate(s):
            index = ord(c) - ord('a')

            current += i - lastSeen[index]

            ans += current

            lastSeen[index] = i

        return ans
        