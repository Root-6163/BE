### 1. Overview of the Practical (What You Need to Know)

This practical tests your ability to solve a **combinatorial optimization problem**—the **0-1 Knapsack Problem**—where you must maximize total profit without exceeding a weight limit, under the strict constraint that items cannot be broken into fractions (`0` = leave it, `1` = take it completely).

* **Why Brute Force fails:** Checking every subset of $n$ items takes $O(2^n)$ time. For 30 items, that is over 1 billion operations.
* **How your code solves it:** Your Java code uses **Top-Down Dynamic Programming (Memoization)**. It breaks the problem into smaller subproblems (fewer items, smaller capacity) and stores their answers in a 2D array (`arr[n+1][w+1]`), bringing the time complexity down from exponential $O(2^n)$ to pseudo-polynomial **$O(n \times W)$**.
* **Important Practical Viva Tip:** Notice that your assignment title mentions *"Dynamic Programming or Branch and Bound"*, and your theory section explains Branch and Bound, **but your actual Java code implements Dynamic Programming**. Examiners frequently catch this discrepancy—knowing the difference between the two will guarantee you full marks in the viva.

---

### 2. Expected Examiner Viva Questions & Deep Solutions

#### **Q1. What is the difference between 0-1 Knapsack and Fractional Knapsack? Which algorithm solves each?**

* **Deep Solution:**
* **Fractional Knapsack:** You can break items into pieces (e.g., gold dust, sugar). Because you can take fractions, the **Greedy Algorithm** (sorting by highest $\frac{\text{Profit}}{\text{Weight}}$ ratio and taking as much as possible) always gives the optimal answer in $O(n \log n)$ time.
* **0-1 Knapsack:** Items are indivisible (e.g., laptops, bricks, watches)—you either take the whole item (`1`) or leave it (`0`). Greedy fails here because taking the highest-ratio item might leave awkward unused capacity that prevents a better combination of two other items. Therefore, **Dynamic Programming** or **Branch and Bound** is required.



---

#### **Q2. Why does the Greedy approach fail for 0-1 Knapsack? Give a quick counter-example.**

* **Deep Solution:**
Suppose Capacity $W = 50$, and we have 3 items:
* **Item 1:** Weight = $10$, Value = $60$ (Ratio = $6.0$)
* **Item 2:** Weight = $20$, Value = $100$ (Ratio = $5.0$)
* **Item 3:** Weight = $30$, Value = $120$ (Ratio = $4.0$)
* **Greedy Choice:** Picks Item 1 (Ratio $6.0$) and Item 2 (Ratio $5.0$). Total Weight = $10 + 20 = 30$. Remaining capacity is $20$, so Item 3 ($30$) cannot fit. **Greedy Profit = $160$.**
* **Optimal DP Choice:** Skips Item 1 and picks Item 2 + Item 3. Total Weight = $20 + 30 = 50$. **Optimal Profit = $220$.**



---

#### **Q3. Look at your code: Is this Top-Down DP or Bottom-Up DP? How do they differ?**

* **Deep Solution:**
Your code is **Top-Down Dynamic Programming (Memoization)**.
* **Top-Down (Memoization — Your Code):** Starts from the main problem (`n` items, capacity `W`) and recursively breaks it down toward the base cases (`n == 0` or `w == 0`). It uses a 2D array initialized to `-1` (`arr[n][w] != -1`) to cache results and avoid redundant recursive calls.
* **Bottom-Up (Tabulation):** Uses iterative nested `for` loops (no recursion) to fill a 2D DP table starting from row `0` and column `0` up to `dp[n][W]`. Bottom-Up avoids recursion call-stack overhead, whereas Top-Down only computes states that are actually needed.



---

#### **Q4. Explain the recurrence relation used in your code.**

* **Deep Solution:**
At every item $n$ and remaining capacity $w$, your code evaluates:

$$K(n, w) = \begin{cases} 0 & \text{if } n = 0 \text{ or } w = 0 \\ K(n - 1, w) & \text{if } \text{weight}[n-1] > w \\ \max\big(\text{values}[n-1] + K(n - 1, w - \text{weight}[n-1]),\; K(n - 1, w)\big) & \text{if } \text{weight}[n-1] \le w \end{cases}$$


* If the item is heavier than remaining capacity $w$, we have no choice but to exclude it.
* Otherwise, we compute both branches—**including** the item (gaining its value, losing its weight capacity) vs. **excluding** it (keeping capacity intact)—and take the maximum.



---

#### **Q5. Why did you initialize the 2D array size to `[n + 1][w + 1]` and fill it with `-1`?**

* **Deep Solution:**
* **Size `[n + 1][w + 1]`:** We need indices from `0` to `n` (representing 0 items up to $n$ items) and `0` to `W` (representing capacity 0 up to $W$). In Java, an array of size `n + 1` gives valid indices `0` through `n`, preventing `ArrayIndexOutOfBoundsException`.
* **Filled with `-1`:** Knapsack profits can legitimately be `0` (for example, when capacity is `0` or no items fit). If we left the array initialized to Java's default `0`, the program wouldn't know whether `arr[i][j] == 0` means *"unvisited"* or *"visited and the max profit is 0"*. `-1` unambiguously marks an uncomputed state.



---

#### **Q6. What is the Time and Space Complexity of your program, and why is it called "Pseudo-Polynomial"?**

* **Deep Solution:**
* **Time Complexity:** **$O(n \times W)$**. There are $(n + 1) \times (W + 1)$ states in the 2D table. Because of memoization, each state is computed at most once in $O(1)$ work.
* **Space Complexity:** **$O(n \times W) + O(n)$** (auxiliary recursion stack depth of $n$), which simplifies to **$O(n \times W)$**.
* **Why Pseudo-Polynomial?** The runtime depends on the *numeric value* of $W$, not the number of bits needed to represent $W$. If $W$ is very large (e.g., $W = 10^9$), the array `new int[n + 1][W + 1]` will cause an `OutOfMemoryError` and run very slowly.



---

#### **Q7. Your assignment manual mentions Branch and Bound. When would you use Branch and Bound instead of Dynamic Programming?**

* **Deep Solution:**
1. **When weights are floating-point/non-integer values:** DP relies on array indexing (`arr[n][w]`), which only works with integer capacities. Branch and Bound works smoothly with decimal weights (e.g., `2.75 kg`).
2. **When capacity $W$ is massive:** If $W = 10,000,000$, DP requires huge memory for the table, whereas Branch and Bound uses a state-space tree and **prunes** (cuts off) branches whose upper bound cannot beat the best profit found so far.



---

#### **Q8. In your code's hardcoded input (`val = {80, 110, 135}`, `wt = {15, 20, 35}`, `W = 60`), which exact items were selected to get `245`?**

* **Deep Solution:**
* **Selected:** Item 2 (Weight `20`, Value `110`) and Item 3 (Weight `35`, Value `135`).
* **Total Weight:** $20 + 35 = 55 \le 60$ (5 units of capacity remain unused).
* **Total Value:** $110 + 135 = 245$.
* *(Note: If you want to print the selected items during the exam, you trace backward from `arr[n][W]`: if `arr[i][w] != arr[i-1][w]`, item `i` was included, so print it and subtract `wt[i-1]` from `w`).*
