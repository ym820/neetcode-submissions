class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        col = [set() for i in range(9)]
        row = [set() for i in range(9)]
        box = [[set() for i in range(3)] for j in range(3)]
        
        for i in range(len(board)):
            for j in range(len(board[0])):
                value = board[i][j]
                if value == '.':
                    continue

                if value in row[i] or value in col[j] or value in box[i//3][j//3]:
                    return False
                
                row[i].add(value)
                col[j].add(value)
                box[i//3][j//3].add(value)
        
        return True