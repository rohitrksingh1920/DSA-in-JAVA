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

        