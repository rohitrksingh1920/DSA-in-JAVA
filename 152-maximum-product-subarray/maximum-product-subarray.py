class Solution:
    def maxProduct(self, nums):
        n = len(nums)
        currMin = nums[0]
        currMax = nums[0]
        maxPro = nums[0]

        for i in range(1, n):
            temp = max(nums[i], nums[i]*currMin, nums[i]*currMax)

            currMin = min(nums[i], nums[i]*currMax, nums[i]*currMin)

            currMax = temp

            maxPro = max(maxPro, currMax)

        return maxPro