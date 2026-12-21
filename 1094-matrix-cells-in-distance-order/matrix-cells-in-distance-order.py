class Solution:
    def allCellsDistOrder(self, rows: int, cols: int, rCenter: int, cCenter: int) -> list[list[int]]:
        distances = []
        result = []
        for row in range(rows):
            for col in range(cols):
                dist = abs(rCenter - row) + abs(cCenter - col)
                distances.append([dist,row,col])
        distances.sort()
        for dist,row,col in distances:
            result.append([row,col])
        return result