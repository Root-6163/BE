Here is a **line-by-line explanation of the Python N-Queens program** (which fulfills the exact requirement of placing the first queen at a user-specified position and solving the rest via backtracking).

---

### 1. Printing the Chessboard

```python
def print_board(board):
    for row in board:
        print(" ".join(map(str, row)))

```

* **`def print_board(board):`**: Loops through each `row` in the 2D matrix `board`.
* **`" ".join(map(str, row))`**: Converts each integer (`0` or `1`) in the row to a string and joins them with spaces so the output prints cleanly as a grid rather than Python brackets like `[1, 0, 0...]`.

---

### 2. Safety Check Function (`is_valid`)

Before placing a queen at `(row, col)`, we must ensure no existing queen can attack that square horizontally or diagonally. *(We don't need to check the vertical column because our solver places only one queen per column).*

```python
def is_valid(board, row, col, n):
    # Check entire row (both left and right, in case first queen was pre-placed)
    for j in range(n):
        if j != col and board[row][j] == 1:
            return False

```

* **Horizontal Row Check:** Scans every column `j` in the current `row`. If another queen (`1`) is already sitting in that row (ignoring `col` itself), it returns `False` (unsafe).
* **Why check both left and right?** Because the user can pre-place the first queen anywhere on the board (for example, at column `5`), a queen placed earlier at column `2` must also avoid attacking the pre-placed queen to its right.

```python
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

```

* **Left Diagonals Check:**
* **Upper-Left (`i -= 1, j -= 1`):** Moves up-and-left step by step until hitting the top (`i < 0`) or left edge (`j < 0`).
* **Lower-Left (`i += 1, j -= 1`):** Moves down-and-left step by step until hitting the bottom (`i >= n`) or left edge (`j < 0`).



```python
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

```

* **Right Diagonals Check:** Scans upper-right (`i -= 1, j += 1`) and lower-right (`i += 1, j += 1`) in the exact same way to guard against the pre-placed first queen.
* **`return True`**: If no queens were found along the row or any of the 4 diagonal directions, the square is safe.

---

### 3. Recursive Backtracking Solver (`solve_n_queen`)

```python
def solve_n_queen(board, col, n, fixed_col):
    # Base case: all columns processed
    if col >= n:
        return True

```

* **`if col >= n: return True`**: The **Base Case**. Since we place one queen per column from `0` to `n - 1`, reaching `col == n` means all `N` queens have been placed safely on the board.

```python
    # Skip the column where the first queen is already placed
    if col == fixed_col:
        return solve_n_queen(board, col + 1, n, fixed_col)

```

* **`if col == fixed_col:`**: When the recursion reaches the column where the user already placed the first queen, it skips modifying that column and moves directly to `col + 1`.

```python
    # Try placing a queen in every row of the current column
    for row in range(n):
        if is_valid(board, row, col, n):
            board[row][col] = 1
            if solve_n_queen(board, col + 1, n, fixed_col):
                return True
            board[row][col] = 0  # Backtrack

    return False

```

* **Trying Rows (`for row in range(n):`):** Tests placing a queen in row `0`, `1`, ..., `n - 1` of the current column `col`:
1. **`if is_valid(board, row, col, n):`**: Checks if `(row, col)` is safe.
2. **`board[row][col] = 1`**: Tentatively places the queen (`1`) on the board.
3. **`if solve_n_queen(board, col + 1, n, fixed_col): return True`**: Recursively tries to place queens in the remaining columns. If that succeeds, it bubbles `True` all the way up.
4. **`board[row][col] = 0` (Backtrack):** If placing a queen at `(row, col)` leads to a dead end in a later column where no queen can fit, execution returns here, erases the queen (`0`), and moves to the next `row` in the loop.


* **`return False`**: If every single row in `col` was tried and none worked, returns `False` to trigger backtracking in the previous column.

---

### 4. Main Block (User Input & Board Setup)

```python
if __name__ == "__main__":
    n = int(input("Enter board size N (e.g., 8): "))
    first_row = int(input(f"Enter row (0 to {n - 1}) for first Queen: "))
    first_col = int(input(f"Enter column (0 to {n - 1}) for first Queen: "))

    board = [[0] * n for _ in range(n)]
    board[first_row][first_col] = 1

```

* **`board = [[0] * n for _ in range(n)]`**: Creates an $N \times N$ 2D list filled with `0`s (representing empty squares).
* **`board[first_row][first_col] = 1`**: Places the first queen at the exact coordinates entered by the user before calling `solve_n_queen(board, 0, n, first_col)`.
