class Solution:
    def subarrayGCD(self, nums: list[int], k: int) -> int:
        i = 0
        j = 0 
        gcd = 0
        count = 0
        while i < len(nums):
            if j == len(nums):
                i += 1
                j = i
                gcd = 0
                continue
            gcd = math.gcd(gcd,nums[j])
            if gcd == k :
                count += 1
            j += 1
        return count