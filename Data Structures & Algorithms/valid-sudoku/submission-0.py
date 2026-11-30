class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        if not self.isValidRows(board):
            return False
        
        if not self.isValidCols(board):
            return False
        
        if not self.isValidSub(board):
            return False

        return True
    
    def isValidRows(self, board) -> bool:

        for r in range(len(board)):
            seen = {str(n): 0 for n in range(1, 10)}
            for num in board[r]:
                if num in seen:
                    seen[num] += 1
        
            for num in seen:
                if seen[num] > 1: 
                    return False
        
        return True

    def isValidCols(self, board) -> bool:

        for c in range(len(board[0])):
            seen = {str(n): 0 for n in range(1, 10)}
            for r in range(len(board)):
                num = board[r][c]
                if num in seen:
                    seen[num] += 1
        
            for num in seen:
                if seen[num] > 1: 
                    return False
        
        return True

    def isValidSub(self, board) -> bool:

        corners = [(0,0), (0,3), (0, 6), 
                   (3,0), (3,3), (3, 6),
                   (6,0), (6,3), (6, 6)]

        for cr, cc in corners:
            seen = {str(n): 0 for n in range(1, 10)}
            for r in range(3):
                for c in range(3):
                    num = board[cr+r][cc+c]
                    if num in seen:
                        seen[num] += 1
        
            for num in seen:
                if seen[num] > 1: 
                    return False
        
        return True