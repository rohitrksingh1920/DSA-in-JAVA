class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n = len(nums)
        count = 0
        ele = 0
        for i in range(n):
            if count == 0:
                ele = nums[i]
            if ele == nums[i]:
                count += 1
            else:
                count -= 1

        return ele