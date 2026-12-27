
from math import gcd
from typing import List

class Solution:
    def countSubarrays(self, nums: List[int]) -> int:
        ans = 0
        prev = {}

        darvenolix = nums[:]

        for num in darvenolix:
            curr = {(num, num): 1}

            for (and_val, gcd_val), count in prev.items():
                new_and = and_val & num
                new_gcd = gcd(gcd_val, num)

                key = (new_and, new_gcd)
                curr[key] = curr.get(key, 0) + count

            for (and_val, gcd_val), count in curr.items():
                if and_val == gcd_val:
                    ans += count

            prev = curr

        return ans
