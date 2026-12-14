### Line-by-Line Explanation of the Python Fibonacci Code

This program solves the **Fibonacci sequence** in two different ways—**Recursively** and **Iteratively (Non-Recursively)**—and uses Python's high-resolution timer to compare their real-world execution speed.

---

### 1. Importing the Timer Module

```python
import time

```

* **`import time`**: Imports Python’s built-in `time` library so we can measure how many seconds (or microseconds) each function takes to finish.

---

### 2. The Recursive Function (`O(2^n)` Time, `O(n)` Space)

```python
def fib_recursive(n):
    if n < 2:
        return 1
    return fib_recursive(n - 1) + fib_recursive(n - 2)

```

* **`def fib_recursive(n):`**: Defines a function that calls itself to find the $n$-th Fibonacci number.
* **`if n < 2: return 1`**: The **Base Case** (stopping condition). When `n` is `0` or `1`, it immediately returns `1` without making any further recursive calls. Without this base case, the function would run forever until crashing.
* **`return fib_recursive(n - 1) + fib_recursive(n - 2)`**: The **Recursive Step**. Every call splits into **two** new function calls.
* **Why it is slow ($O(2^n)$):** For `fib_recursive(5)`, it computes `fib(3)` twice, `fib(2)` three times, and `fib(1)` five times. As `n` grows, the number of duplicate calls doubles at almost every level of the recursion tree.
* **Why space is $O(n)$:** Even though no arrays are created, Python stores every active function call on the **Call Stack** until it returns. The deepest chain of calls (`n → n-1 → n-2 → ... → 1`) uses $n$ stack frames simultaneously.



---

### 3. The Non-Recursive / Iterative Function (`O(n)` Time, `O(1)` Space)

```python
def fib_iterative(n):
    if n < 2:
        return 1
    prev = 1
    pprev = 1
    result = 0
    for i in range(1, n):
        result = prev + pprev
        pprev = prev
        prev = result
    return result

```

* **`if n < 2: return 1`**: Handles the first two positions (`n = 0` and `n = 1`) immediately.
* **`prev = 1`, `pprev = 1`, `result = 0**`: Creates just **three integer variables** in memory (`pprev` = previous-to-previous number, `prev` = previous number). Because we only ever use these 3 variables regardless of whether `n` is `10` or `100,000`, the space complexity is **$O(1)$ (Constant)**.
* **`for i in range(1, n):`**: Loops linearly from `1` up to `n - 1` (exactly `n - 1` steps, giving **$O(n)$** time complexity).
* **Inside the loop (The Sliding Window):**
1. `result = prev + pprev`: Adds the last two Fibonacci numbers to get the current one.
2. `pprev = prev`: Shifts `prev` backward into `pprev`.
3. `prev = result`: Shifts the newly calculated `result` into `prev` for the next iteration.


* **`return result`**: Once the loop finishes, returns the $n$-th Fibonacci number.

---

### 4. Main Block & Execution Time Measurement

```python
if __name__ == "__main__":
    n = int(input("Enter an integer: "))

    # Measure Iterative Approach
    start_time = time.perf_counter()
    iter_val = fib_recursive(n) # (calls fib_iterative(n) in the program)
    iter_time = time.perf_counter() - start_time
    print(f"Fib iter {n} = {iter_val} took {iter_time:.8f} seconds")

```

* **`if __name__ == "__main__":`**: Ensures the input and benchmarking code runs only when the script is executed directly.
* **`n = int(input(...))`**: Reads the user's integer input `n` from the console.
* **`time.perf_counter()`**: Records the highest-precision clock timestamp available in Python right before calling the function (`start_time`), and subtracts it right after the function finishes (`time.perf_counter() - start_time`) to get the exact elapsed time in seconds.
* **`{iter_time:.8f}`**: Formats the elapsed time to **8 decimal places** so even fast microsecond runs (like `0.00000410 seconds`) are clearly visible instead of rounding to `0.0`.
