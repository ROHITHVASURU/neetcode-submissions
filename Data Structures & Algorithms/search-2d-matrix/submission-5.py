class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix[0])
        n = len(matrix)
        left, right = 0, (m * n) - 1

        while left <= right:
            
            mid = (left + right) // 2

            row, col = divmod(mid, m)
            
            if matrix[row][col] == target:
                return True

            if matrix[row][col] < target:
                left = mid + 1
            else:
                right = mid - 1
        return False