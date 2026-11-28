class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])

        l = 0
        r = m * n - 1

        while r >= l:
            mid = l + (r-l) // 2

            row = mid // n
            col = mid % n
            print(row, col)

            if matrix[row][col] == target:
                return True
            elif target > matrix[row][col]:
                l = mid + 1
            else:
                r = mid - 1
        
        return False