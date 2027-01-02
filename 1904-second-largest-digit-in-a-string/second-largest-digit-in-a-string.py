class Solution:
    def secondHighest(self, s: str) -> int:
        digits = set()
        for i in s:
            if  ( i >= '0' and i <= '9'):
                digits.add(int(i))
        if len(digits) <= 1:
            return -1
        return sorted(digits)[-2]