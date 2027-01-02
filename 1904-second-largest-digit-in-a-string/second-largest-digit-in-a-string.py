class Solution:
    def secondHighest(self, s: str) -> int:
        d = set()

        for ch in s:
            if ch.isdigit():
                d.add(int(ch))

        if len(d) < 2:
            return -1

        d = sorted(d, reverse=True)
        return d[1]
