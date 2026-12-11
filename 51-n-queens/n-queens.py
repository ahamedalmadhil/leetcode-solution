class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        res: list[list[str]] = []
        board = [["."] * n for _ in range(n)]

        cols: set[int] = set()
        main_diags: set[int] = set()  # r - c
        anti_diags: set[int] = set()  # r + c

        def backtrack(row: int) -> None:
            if row == n:
                res.append(["".join(r) for r in board])
                return

            for col in range(n):
                d1 = row - col
                d2 = row + col

                if col in cols or d1 in main_diags or d2 in anti_diags:
                    continue

                # Place queen and mark attack lines
                board[row][col] = "Q"
                cols.add(col)
                main_diags.add(d1)
                anti_diags.add(d2)

                backtrack(row + 1)

                # Backtrack and undo placement
                board[row][col] = "."
                cols.remove(col)
                main_diags.remove(d1)
                anti_diags.remove(d2)

        backtrack(0)
        return res