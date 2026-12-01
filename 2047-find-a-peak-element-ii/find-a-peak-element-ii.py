class Solution:
    def findPeakGrid(self, mat: list[list[int]]) -> list[int]:
        rows, cols = len(mat), len(mat[0])
        left_col, right_col = 0, cols - 1

        while left_col <= right_col:
            mid = (left_col + right_col) // 2

            max_row = 0
            for r in range(1, rows):
                if mat[r][mid] > mat[max_row][mid]:
                    max_row = r

            curr_val = mat[max_row][mid]
            left_val = mat[max_row][mid - 1] if mid > 0 else -1
            right_val = mat[max_row][mid + 1] if mid + 1 < cols else -1

            if curr_val > left_val and curr_val > right_val:
                return [max_row, mid]
            if left_val > curr_val:
                right_col = mid - 1
            else:
                left_col = mid + 1

        return [-1, -1]
        