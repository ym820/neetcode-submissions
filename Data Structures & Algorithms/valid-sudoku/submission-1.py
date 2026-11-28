class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [[set() for i in range(3)] for j in range(3)]

        for i in range(9):
            for j in range(9):
                number = board[i][j]
                if number == '.': continue
                if number in rows[i] or number in cols[j] or number in boxes[i//3][j//3]:
                    return False
                else:
                    rows[i].add(number)
                    cols[j].add(number)
                    boxes[i//3][j//3].add(number)
        
        return True
