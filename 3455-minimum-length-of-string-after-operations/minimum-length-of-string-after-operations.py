class Solution:
    def minimumLength(self, s: str) -> int:
        freq = {}
        for i in s:
            if i not in freq:
                freq[i] = 1
            else :
                freq[i] += 1
        min_len = 0
        for j in freq.values():
            if j <= 2:
                min_len += j
            else:
                if j % 2 == 0:
                    min_len += 2
                else:
                    min_len += 1
        return min_len