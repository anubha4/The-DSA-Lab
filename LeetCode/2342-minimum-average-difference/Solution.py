class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:

        n = len(nums)
        leftSum = 0
        rightSum = sum(nums)

        minDiff = float('inf')
        ans = 0

        for i in range(n):
            leftSum += nums[i]
            rightSum -= nums[i]

            leftAvg = leftSum // (i + 1)

            if i == n - 1:
                rightAvg = 0
            else:
                rightAvg = rightSum // (n - i - 1)

            diff = abs(leftAvg - rightAvg)

            if diff < minDiff:
                minDiff = diff
                ans = i

        return ans