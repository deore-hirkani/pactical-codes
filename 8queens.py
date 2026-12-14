N = 8
def print_board(board):
    for row in board:
        for cell in row:
            if cell == 1:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


def is_safe(board, row, col):
    for i in range(col):
        if board[row][i]:
            return False

    i = row
    j = col
    while (i >= 0 and j >= 0):
        if (board[i][j]):
            return False
        i -= 1
        j -= 1

    i = row
    j = col
    while (i < N and j >= 0):
        if (board[i][j]):
            return False
        i += 1
        j -= 1

    return True


def solve_queens(board, col):
    if col >= N:
        return True

    for row in range(N):
        if is_safe(board, row, col):
            board[row][col] = 1
            if solve_queens(board, col + 1):
                return True
            board[row][col] = 0

    return False


board = []
for i in range(N):
    row = [0] * N
    board.append(row)

if solve_queens(board, 0):
    print("Solution exists \n")
    print_board(board)
else:
    print("No solution exists")
