class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        count = 0
        for i in range(m):
            low = 0
            high = n-1
            ans = 0
            while low <= high:
                mid = (low + high)//2
                if grid[i][mid] < 0:
                    ans = mid
                    high = mid -1
                else :
                    low = mid + 1
            if grid[i][ans] < 0 :
                count += (n-ans)
        return count