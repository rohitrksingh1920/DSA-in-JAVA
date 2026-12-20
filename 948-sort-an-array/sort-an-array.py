# class Solution:
#     def sortArray(self, nums: list[int]) -> list[int]:
#         if len(nums) <= 1:
#             return nums

#         mid = len(nums) // 2
#         l = self.sortArray(nums[:mid])
#         r = self.sortArray(nums[mid:])

#         result = []
#         i = j = 0

#         while i < len(l) and j < len(r):
#             if l[i] <= r[j]:
#                 result.append(l[i])
#                 i += 1
#             else:
#                 result.append(r[j])
#                 j += 1

#         return result + l[i:] + r[j:]










class Solution:
    def sortArray(self, nums):
        if len(nums) <= 1:
            return nums

        mid = len( nums) // 2

        l = self.sortArray(nums[:mid])
        r = self.sortArray(nums[mid:])

        result = []
        i = j = 0

        while i < len(l) and j < len(r):
            if l[i] <= r[j]:
                result.append(l[i])
                i += 1

            else:
                result.append(r[j])
                j += 1

        return result + l[i:] + r[j:]