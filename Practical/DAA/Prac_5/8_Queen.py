def print_board(board):
    for row in board:
        print(" ".join(map(str, row)))

def is_valid(board, row, col, n):
    # Check entire row (both left and right, in case first queen was pre-placed)
    for j in range(n):
        if j != col and board[row][j] == 1:
            return False

    # Check upper-left diagonal
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check lower-left diagonal
    i, j = row + 1, col - 1
    while i < n and j >= 0:
        if board[i][j] == 1:
            return False
        i += 1
        j -= 1

    # Check upper-right diagonal
    i, j = row - 1, col + 1
    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    # Check lower-right diagonal
    i, j = row + 1, col + 1
    while i < n and j < n:
        if board[i][j] == 1:
            return False
        i += 1
        j += 1

    return True

def solve_n_queen(board, col, n, fixed_col):
    # Base case: all columns processed
    if col >= n:
        return True

    # Skip the column where the first queen is already placed
    if col == fixed_col:
        return solve_n_queen(board, col + 1, n, fixed_col)

    # Try placing a queen in every row of the current column
    for row in range(n):
        if is_valid(board, row, col, n):
            board[row][col] = 1
            if solve_n_queen(board, col + 1, n, fixed_col):
                return True
            board[row][col] = 0  # Backtrack

    return False

if __name__ == "__main__":
    n = int(input("Enter board size N (e.g., 8): "))
    first_row = int(input(f"Enter row (0 to {n - 1}) for first Queen: "))
    first_col = int(input(f"Enter column (0 to {n - 1}) for first Queen: "))

    board = [[0] * n for _ in range(n)]
    board[first_row][first_col] = 1

    print("\nInitial Board with First Queen Placed:")
    print_board(board)

    print("\nFinal N-Queens Matrix:")
    if solve_n_queen(board, 0, n, first_col):
        print_board(board)
    else:
        print("Solution does not exist")
