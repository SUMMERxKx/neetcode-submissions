class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROW = len(matrix)
        COL = len(matrix[0])

        l, r = 0, ROW * COL - 1

        while l <= r:

            mid = (l + r) //2

            row = mid //COL
            col = mid % COL

            if target > matrix[row][col]:
                l = mid + 1
            elif target < matrix[row][col]:
                r = mid - 1
            else:
                return True
        return False
                


        