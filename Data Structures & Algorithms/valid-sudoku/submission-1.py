class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols = defaultdict(set)
        rows = defaultdict(set)
        box = defaultdict(set)

        for r in range(9):
            for c in range(9):
                num = board[r][c]
                if num == '.':
                    continue
                if num in rows[r] or num in cols[c] or num in box[(r//3, c//3)]:
                    return False
                
                rows[r].add(num)
                cols[c].add(num)
                box[(r//3,c//3)].add(num)
        
        return True