class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        n = len(nums)
        currMin = nums[0]
        currMax = nums[0]
        maxPro = nums[0]

        for i in range(1, n):
            temp = max(nums[i], nums[i] * currMin, nums[i] * currMax)
            currMin = min(nums[i], nums[i] * currMin, nums[i] * currMax)
            
            currMax = temp

            maxPro = max(maxPro, currMax)

        return maxPro