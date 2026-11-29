from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [0] * len(board)
        cols = [0] * len(board[0])
        sections = [0] * 9
        for y in range(len(board)):
            for x in range(len(board[0])):
                item = board[y][x]
                if item == ".":
                    continue
                section = (x//3) * 3 + (y//3)
                bit_index = int(item) - 1
                mask = 1 << bit_index
                if (
                    rows[y] | mask == rows[y] or
                    cols[x] | mask == cols[x] or
                    sections[section] | mask == sections[section]
                ):
                    return False
                rows[y] |= mask
                cols[x] |= mask
                sections[section] |= mask

        return True

