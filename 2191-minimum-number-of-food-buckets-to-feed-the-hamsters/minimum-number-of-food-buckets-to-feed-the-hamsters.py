class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        hamsters = list(hamsters)

        for i in range(n):
            if hamsters[i] == 'H':

                if i > 0 and hamsters[i - 1] == 'B':
                    continue

                if i + 1 < n and hamsters[i + 1] == '.':
                    hamsters[i + 1] = 'B'
                    buckets += 1

                elif i > 0 and hamsters[i - 1] == '.':
                    hamsters[i - 1] = 'B'
                    buckets += 1

                else:
                    return -1

        return buckets
