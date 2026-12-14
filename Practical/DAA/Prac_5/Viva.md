### Viva Questions & Answers: N-Queens Problem (Assignment A5)

#### **1. What is the N-Queens problem?**

The N-Queens problem is a classic **constraint satisfaction puzzle** where you must place $N$ chess queens on an $N \times N$ chessboard such that **no two queens attack each other**. This means no two queens can share the same **row**, **column**, or **diagonal**.

#### **2. What is Backtracking, and how does it work in N-Queens?**

**Backtracking** is an algorithmic strategy that builds a solution incrementally, one step at a time, and abandons a partial path (**backtracks**) the moment it violates any problem constraint.

* In N-Queens, we place one queen per column. If we reach a column where no row is safe, we undo (`board[row][col] = 0`) the queen placed in the previous column and try its next valid row.

#### **3. How does Backtracking differ from Brute Force?**

* **Brute Force** generates all $N^N$ (or $\binom{N^2}{N}$) possible board configurations first and checks validity only at the end.
* **Backtracking** checks safety (`is_valid`) *at every step* before placing a queen. If a conflict occurs at column 2, it immediately prunes (skips) all millions of branches beneath that placement, drastically reducing execution time.

#### **4. For which values of $N$ does a solution exist? How many solutions exist for $N = 8$?**

* **Existence:** Solutions exist for **$N = 1$** and all **$N \ge 4$**. **No solution exists for $N = 2$ or $N = 3$** (the board is too small to avoid row/column/diagonal collisions).
* **For $N = 8$:** There are **92 distinct solutions** in total (and **12 fundamental solutions** if rotations and reflections are excluded).

#### **5. Why doesn't `is_valid()` need to check the vertical column for another queen?**

Because our recursive solver `solve_n_queen(board, col, ...)` places **at most one queen per column** and moves to `col + 1` immediately after placing a queen (and skips `fixed_col` where the first queen sits). Therefore, two queens can never be placed in the same column.

#### **6. Why did we check both left and right diagonals in our modified `is_valid()` function?**

In standard N-Queens where queens are placed strictly left-to-right from column `0`, you only need to check the left side because columns to the right are empty. However, in this assignment, the **first queen is pre-placed at any `(first_row, first_col)**`—so queens placed in columns to the *left* of `first_col` must also check to their *right* so they don't attack the pre-placed queen.

#### **7. What is the Time and Space Complexity of the N-Queens Backtracking algorithm?**

* **Time Complexity:** **$O(N!)$** — In the worst case, the first column has $N$ choices, the second has at most $N - 1$, the third at most $N - 2$, etc. (while naive brute force without pruning would be $O(N^N)$).
* **Space Complexity:** **$O(N^2)$** to store the $N \times N$ board matrix, plus **$O(N)$** auxiliary space for the recursion call stack. *(Note: Space can be optimized to $O(N)$ using a 1D array `pos[col] = row` instead of a 2D matrix).*

#### **8. What is a State-Space Tree in Backtracking?**

A **State-Space Tree** is a conceptual tree representing all possible choices at each step:

* The **root** represents an empty board (or board with only the first queen).
* Each **level** represents placing a queen in the next column.
* **Dead ends** (invalid placements) are pruned, and **leaf nodes at depth $N$** represent valid complete solutions.

#### **9. How can you optimize the `is_valid()` check from $O(N)$ to $O(1)$ time?**

Instead of scanning loops across rows and diagonals every time, you can maintain three boolean lookup arrays/sets:

1. `rows[r]`: Tracks if row `r` is occupied.
2. `main_diag[r - c + N - 1]`: Tracks if the upper-left to lower-right diagonal is occupied (every cell on the same main diagonal has the same `row - col` value).
3. `anti_diag[r + c]`: Tracks if the lower-left to upper-right diagonal is occupied (every cell on the same anti-diagonal has the same `row + col` value).

#### **10. What are real-world applications of Backtracking and Constraint Satisfaction?**

* **Puzzle & Game Solvers:** Sudoku, Crossword puzzles, Peg Solitaire.
* **Combinatorial Optimization:** Graph Coloring, Hamiltonian Cycle, Subset Sum problem.
* **Scheduling & Resource Allocation:** University exam timetabling, shift scheduling, and VLSI circuit routing without wire crossings.
