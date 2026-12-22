# class Solution:
#     def maxArea(self, height: list[int]) -> int:
#         n = len(height)

#         left = 0
#         right = n - 1

#         maxWater = 0

#         while left < right:
#             width = right - left

#             h = min(height[left], height[right])

#             area = width * h

#             maxWater = max(area, maxWater)

#             if height[left] < height[right]:
#                 left += 1

#             else:
#                 right -= 1

#         return maxWater











class Solution:
    def maxArea(self, height):
        left = 0
        right = len(height) - 1
        maxWater = 0

        while left < right:
            width = right - left

            h = min(height[left], height[right])

            area = width * h

            maxWater = max(area, maxWater)

            if height[left] < height[right]:
                left += 1
            
            else:
                right -= 1

        return maxWater
