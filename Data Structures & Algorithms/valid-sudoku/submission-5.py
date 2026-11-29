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
            seen = set()
            for item in row:
                if item != "." and item in seen:
                    return False
                else:
                    seen.add(item)
        return True

    def has_valid_cols(self, board) -> bool:
        for i in range(len(board[0])):
            seen = set()
            col = [row[i] for row in board if row[i] != "."]
            for item in col:
                if item != "." and item in seen:
                    return False
                else:
                    seen.add(item)
        return True

    def has_valid_sections(self, board) -> bool:
        for section_x in range(3):
            for section_y in range(3):
                seen = set()
                for dx in range(3):
                    for dy in range(3):
                        x = (section_x * 3) + dx
                        y = (section_y * 3) + dy
                        item = board[y][x]
                        if item != "." and item in seen:
                            return False
                        else:
                            seen.add(item)
        return True

    def has_valid_counts(self, items):
        items = [x for x in items if x != "."]
        items_set = set(items)
        if len(items) != len(items_set):
            return False
        return True