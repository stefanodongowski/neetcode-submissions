from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        sections = defaultdict(set)
        for y in range(len(board)):
            for x in range(len(board[0])):
                item = board[y][x]
                if item == ".":
                    continue
                    
                if x in rows and item in rows[x]:
                    print("Invalid row")
                    return False

                if y in cols and item in cols[y]:
                    print("Invalid col " + str(y))
                    return False

                section = (x//3, y//3)
                if section in sections and item in sections[section]:
                    print("Invalid section")
                    return False

                rows[x].add(item)
                cols[y].add(item)
                sections[section].add(item)

        return True

