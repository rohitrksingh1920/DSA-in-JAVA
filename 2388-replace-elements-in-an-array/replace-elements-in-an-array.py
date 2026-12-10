class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {num: i for i, num in enumerate(nums)}

        for old, new in operations:
            idx = pos[old]
            nums[idx] = new

            pos[new] = idx
            del pos[old]

        return nums
