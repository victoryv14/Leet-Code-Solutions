class Solution:
    def countPairs(self, nums: List[int], target: int) -> int:
        n = len(nums)
        i = 0
        j = 1
        count = 0
        while i < n:
            if j >= n:
                i += 1
                j = i + 1
                continue
            if nums[i] + nums[j] < target:
                count += 1
            j += 1
        return count