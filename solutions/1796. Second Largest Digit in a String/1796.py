class Solution:
    def secondHighest(self, s: str) -> int:
        d = sorted({int(c) for c in s if c.isdigit()})
        return d[-2] if len(d) > 1 else -1