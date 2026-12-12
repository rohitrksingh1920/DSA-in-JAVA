
class Solution:
    def nextGreaterElement(self, nums1, nums2):
        stack = []
        d = {}

        for x in nums2:
            while stack and stack[-1] < x:
                d[stack.pop()] = x

            stack.append(x)

        return [d.get(x, -1) for x in nums1]