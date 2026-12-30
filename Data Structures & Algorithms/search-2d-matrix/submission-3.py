class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix[0])
        n = len(matrix)
        left, right = 0, (m * n) - 1

        while left <= right:
            
            mid = (left + right) // 2
            temp_mid = mid

            i, temp_mid = divmod(mid, m)
            
            if matrix[i][temp_mid] == target:
                return True

            if matrix[i][temp_mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return False