def solve(row):
    if row == 8:
        print(board)
        return True
    for col in range(8):
        if all(col != c and abs(row-r) != abs(col-c)
               for r, c in enumerate(board)):
            board.append(col)
            if solve(row+1):
                return True
            board.pop()
    return False
board = []
solve(0)
