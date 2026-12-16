from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        col = defaultdict(set)
        boxes = defaultdict(set)

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    continue
                
                box = (r // 3, c // 3)

                if val in rows[r] or val in col[c] or val in boxes[box]:
                    return False
                
                rows[r].add(val)
                col[c].add(val)
                boxes[box].add(val)
        return True