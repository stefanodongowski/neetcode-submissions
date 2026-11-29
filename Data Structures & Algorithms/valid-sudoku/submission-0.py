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
            counts = Counter(row)
            if not self.has_valid_counts(counts):
                print("Board has invalid rows.")
                return False
        print("Board has valid rows.")
        return True

    def has_valid_cols(self, board) -> bool:
        for i in range(len(board[0])):
            col = [row[i] for row in board]
            counts = Counter(col)
            if not self.has_valid_counts(counts):
                print("Board has invalid columns.")
                return False
        print("Board has valid columns.")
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
                counts = Counter(items)
                if not self.has_valid_counts(counts):
                    print("Board has invalid sections: " + str(section_x) + ", " + str(section_y))
                    print(counts)
                    return False
        print("Board has valid sections.")
        return True

    def has_valid_counts(self, counts):
        for count in counts.items():
            if count[0] != "." and count[1] > 1:
                return False
        return True