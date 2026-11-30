class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        r = (len(matrix) * len(matrix[0])) - 1

        while l <= r:
            index = (l + r) // 2
            rowIndex = index // len(matrix[0])
            colIndex = index % len(matrix[0])

            res = matrix[rowIndex][colIndex]

            if target == res:
                return True
            elif target > res:
                l = index + 1
            else:
                r = index - 1
        
        return False

            