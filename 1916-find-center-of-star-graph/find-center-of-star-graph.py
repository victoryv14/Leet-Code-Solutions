class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        freq = {}
        for i in range(len(edges)):
            for j in edges[i]:
                if j not in freq:
                    freq[j] = 1
                else :
                    freq[j] += 1
        max_freq , max_key = 0, 0
        for key, value in freq.items():
            if value > max_freq :
                max_key = key
                max_freq = value
        return max_key