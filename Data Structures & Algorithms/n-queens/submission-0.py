class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        board = [['.'] * n for _ in range(n)]

        used_columns = set()
        used_main_diag = set()
        used_off_diag = set()

        def backtrack(board, r):
            if r == n:
                res.append([''.join(row) for row in board])
                return 
            
            for c in range(n):
                if c in used_columns or r-c in used_main_diag or \
                    r+c in used_off_diag:
                    continue ### not allowed to use this position
                else:
                    board[r][c] = 'Q'
                    used_columns.add(c)
                    used_main_diag.add(r - c)
                    used_off_diag.add(r + c)

                    backtrack(board, r+1)

                    board[r][c] = '.'
                    used_columns.remove(c)
                    used_main_diag.remove(r - c)
                    used_off_diag.remove(r + c)
        
        backtrack(board, 0)
        return res
