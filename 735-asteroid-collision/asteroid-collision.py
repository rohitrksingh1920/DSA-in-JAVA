# class Solution:
#     def asteroidCollision(self, asteroids: list[int]) -> list[int]:
#         stack = []

#         for asteroid in asteroids:
#             alive = True

#             while stack and asteroid < 0 and stack[-1] > 0:
#                 if stack[-1] < abs(asteroid):
#                     stack.pop()
#                 elif stack[-1] == abs(asteroid):
#                     stack.pop()
#                     alive = False
#                     break
#                 else:
#                     alive = False
#                     break

#             if alive:
#                 stack.append(asteroid)

#         return stack


class Solution:
    def asteroidCollision(self, asteroids):
        s = []
        for x in asteroids:
            while s and x < 0 < s[-1]:
                if s[-1] < -x:
                    s.pop()
                elif s[-1] == -x:
                    s.pop()
                    break
                else:
                    break
            else:
                s.append(x)
        return s