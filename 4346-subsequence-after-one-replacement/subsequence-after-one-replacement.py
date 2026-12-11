class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        pref = [-1] * n
        suff = [-1] * n

        j = 0
        for i in range(m):
            if j < n and s[j] == t[i]:
                pref[j] = i
                j += 1

        if j == n:
            return True

        j = n - 1
        for i in range(m - 1, -1, -1):
            if j >= 0 and s[j] == t[i]:
                suff[j] = i
                j -= 1

        for i in range(n):
            left = (i == 0 or pref[i - 1] != -1)
            right = (i == n - 1 or suff[i + 1] != -1)

            if left and right:
                l = -1 if i == 0 else pref[i - 1]
                r = m if i == n - 1 else suff[i + 1]

                if r - l > 1:
                    return True

        return False
