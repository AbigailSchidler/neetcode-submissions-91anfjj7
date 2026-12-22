class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # use a set of all nums found in row or col or square
        # 3 maps for row col and square
        # key: num 1-9 for r c or s
        # val: set of currently found
        rows = {}
        cols = {}
        squares = {}

        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == '.':
                    continue
                if (i + 1) in rows:
                    if board[i][j] in rows[i+1]:
                        return False
                    rows[i+1].add(board[i][j])
                else:
                    rows[i+1] = set(board[i][j])
                if (j + 1) in cols:
                    if board[i][j] in cols[j+1]:
                        return False
                    cols[j+1].add(board[i][j])
                else:
                    cols[j+1] = set(board[i][j])
                if ((i // 3) * 3 + (j // 3)) in squares:
                    if board[i][j] in squares[(i // 3) * 3 + (j // 3)]:
                        return False
                    squares[(i // 3) * 3 + (j // 3)].add(board[i][j])
                else:
                    squares[(i // 3) * 3 + (j // 3)] = set(board[i][j])
        return True