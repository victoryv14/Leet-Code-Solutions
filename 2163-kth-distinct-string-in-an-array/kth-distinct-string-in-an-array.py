class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = {}
        for i in arr:
            if i not in freq:
                freq[i] = 1
            else:
                freq[i] += 1
        count = 0
        for key, value in freq.items():
            if value == 1:
                count += 1
                if count == k:
                    return key
        return ''