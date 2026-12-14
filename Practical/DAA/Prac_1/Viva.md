### Viva Questions & Answers: Fibonacci Numbers (Assignment 1)

#### **1. What is the Fibonacci sequence?**

The Fibonacci sequence is a series of numbers where each number is the sum of the two preceding ones. Depending on indexing:

* **1-starting (as in your manual):** `1, 1, 2, 3, 5, 8, 13, 21, 34...` where $F(0) = 1, F(1) = 1$.
* **0-starting (standard):** `0, 1, 1, 2, 3, 5, 8, 13, 21...` where $F(0) = 0, F(1) = 1$.

#### **2. What is the Time and Space Complexity of the Recursive vs. Iterative Fibonacci approaches?**

* **Recursive Approach:**
* **Time Complexity:** **$O(2^n)$** (Exponential) — Every call branches into two more calls ($T(n) = T(n-1) + T(n-2) + c$), forming a binary recursion tree with roughly $2^n$ nodes.
* **Space Complexity:** **$O(n)$** (Linear) — Determined by the maximum depth of the call stack ($n$ active frames at once).


* **Non-Recursive (Iterative) Approach:**
* **Time Complexity:** **$O(n)$** (Linear) — A single `for` loop runs $n - 1$ times, computing each value once.
* **Space Complexity:** **$O(1)$** (Constant) — Uses only three variables (`prev`, `pprev`, `result`) regardless of how large $n$ is.



#### **3. Why is the recursive Fibonacci algorithm so slow for large values of $n$ (like $n = 40$)?**

Because of **overlapping subproblems** (redundant recomputation). For example, calling `fib(5)` calculates `fib(3)` twice, `fib(2)` three times, and `fib(1)` five times. As $n$ increases, the number of repeated calculations grows exponentially.

#### **4. What happens if you enter $n = 1000$ in the recursive function vs. the iterative function?**

* **Recursive:** It will either take an astronomical amount of time ($2^{1000}$ operations) or crash immediately with a **`RecursionError: maximum recursion depth exceeded`** (in Python, the default recursion stack limit is 1,000 frames) / **Stack Overflow** (in C++).
* **Iterative:** It finishes in less than a millisecond using $O(1)$ memory. *(Note: In Python, integers have arbitrary precision so `fib(1000)` prints accurately without overflow, whereas in C++ standard `int` overflows after $n = 46$).*

#### **5. How can we optimize the recursive Fibonacci algorithm to run in $O(n)$ time?**

By applying **Dynamic Programming (Memoization)**—storing each computed Fibonacci number in an array or dictionary (`memo[n]`) the first time it is calculated, and returning the cached value in $O(1)$ time whenever it is needed again. This reduces time complexity from **$O(2^n)$** to **$O(n)$**.

#### **6. Can we compute the $n$-th Fibonacci number even faster than $O(n)$?**

Yes, using **Matrix Exponentiation** (raising the matrix $\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$ to the power $n$ via divide-and-conquer), we can find the $n$-th Fibonacci number in **$O(\log n)$** time.

#### **7. What is a base case in recursion, and what happens if we omit it?**

A **base case** is the stopping condition (`if n < 2: return 1`) that returns a direct answer without making further recursive calls. Without a base case, recursion continues infinitely until the program runs out of call-stack memory and crashes (`RecursionError` / Stack Overflow).

#### **8. Which algorithmic paradigm do the Recursive and Iterative Fibonacci solutions belong to?**

* **Naive Recursive Fibonacci:** **Divide and Conquer** (breaks the problem into subproblems `n-1` and `n-2`, though inefficiently because the subproblems overlap).
* **Iterative Fibonacci:** **Dynamic Programming (Space-Optimized Bottom-Up Tabulation)**—builds the solution from the smallest subproblems upward while keeping only the last two states in memory.

#### **9. Why did we use `time.perf_counter()` in Python (or `clock()` in C++)?**

To measure actual **CPU/wall-clock execution time** empirically so we can compare theoretical asymptotic complexity ($O(2^n)$ vs. $O(n)$) against real-world runtime performance on the machine.

#### **10. Where do Fibonacci numbers appear in Computer Science and real life?**

* **Computer Science:** Fibonacci Search technique, Fibonacci Heaps (used to optimize Dijkstra's and Prim's algorithms), pseudorandom number generators, and dynamic programming benchmarks.
* **Nature & Math:** Golden Ratio ($\phi \approx 1.618$, approached by $\frac{F(n)}{F(n-1)}$), spiral phyllotaxis in sunflowers and pinecones, and branching patterns in trees.
