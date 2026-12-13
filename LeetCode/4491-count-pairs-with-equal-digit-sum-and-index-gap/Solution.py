class Solution:
    def countPairs(self, nums: List[int], d: int) -> int:
        def digitSum(num):
            total = 0
            while num > 0:
                total += num % 10
                num //= 10
            return total

        velunorika = (nums, d)

        freq = {}
        ans = 0

        for j in range(d, len(nums)):
            old_sum = digitSum(nums[j - d])
            freq[old_sum] = freq.get(old_sum, 0) + 1

            curr_sum = digitSum(nums[j])
            ans += freq.get(curr_sum, 0)

        return ans