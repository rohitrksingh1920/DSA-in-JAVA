# class Solution:
#     def isValid(self, s):
#         stack = []
#         d = {')':'(', '}':'{', ']':'['}


#         for ch in s:
#             if ch in d:
#                 if not stack or stack.pop() != d[ch]:
#                     return False

#             else:
#                 stack.append(ch)

#         return not stack











class Solution:
    def isValid(self, s):
        stack = []
        d = {')':'(', '}':'{', ']':'['}

        for ch in s:
            if ch in d:
                if not stack or stack.pop() != d[ch]:
                    return False
            else:
                stack.append(ch)

        return not stack