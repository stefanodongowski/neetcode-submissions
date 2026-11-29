from collections import Counter

class Solution:

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        return (
            self.has_valid_rows(board) and 
            self.has_valid_cols(board) and 
            self.has_valid_sections(board)
        )

    
    def has_valid_rows(self, board) -> bool:
        for row in board:
            if not self.has_valid_counts(row):
                return False
        return True

    def has_valid_cols(self, board) -> bool:
        for i in range(len(board[0])):
            col = [row[i] for row in board]
            if not self.has_valid_counts(col):
                return False
        return True

    def has_valid_sections(self, board) -> bool:
        for section_x in range(3):
            for section_y in range(3):
                items = []
                for dx in range(3):
                    for dy in range(3):
                        x = (section_x * 3) + dx
                        y = (section_y * 3) + dy
                        items.append(board[y][x])
                if not self.has_valid_counts(items):
                    return False
        return True

    def has_valid_counts(self, items):
        items = [x for x in items if x != "."]
        items_set = set(items)
        if len(items) != len(items_set):
            return False
        return True