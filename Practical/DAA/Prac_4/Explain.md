### Line-by-Line Explanation of the Java Program

This program solves the **0-1 Knapsack Problem** using **Top-Down Dynamic Programming (Memoization)**. It uses recursion to explore choices and a 2D array (`arr`) to remember previously calculated answers so they are not computed again.

---

### 1. Class Declaration & Recursive Function Signature

```java
public class Solution {
    int getMaximumKnapsackValue(int w, int weight[], int values[], int n, int[][] arr) {

```

* **`public class Solution`**: Defines the main class container for the program.
* **`int getMaximumKnapsackValue(...)`**: Defines the core recursive function that returns an integer (the maximum profit).
* `w`: Remaining capacity of the knapsack.
* `weight[]`: Array storing the weights of all items.
* `values[]`: Array storing the profits/values of all items.
* `n`: Number of items currently being considered (from index `0` to `n-1`).
* `arr[][]`: The 2D memoization table used to store already solved subproblems.



---

### 2. Base Cases (Stopping Conditions)

```java
        // Base Case
        if (n == 0) {
            return 0;
        }
        // Base Case
        if (w == 0) {
            return 0;
        }

```

* **`if (n == 0) return 0;`**: If there are no items left to consider, the maximum value you can get is `0`.
* **`if (w == 0) return 0;`**: If the knapsack has `0` remaining weight capacity, you cannot add any more items, so it returns `0`.

---

### 3. Memoization Check (Dynamic Programming Optimization)

```java
        if (arr[n][w] != -1) {
            return arr[n][w];
        }

```

* **`if (arr[n][w] != -1)`**: Before doing any calculations, the program checks the 2D table `arr` at row `n` and column `w`.
* If the value is **not `-1**`, it means this exact combination of `n` items and capacity `w` was already solved earlier. It immediately returns the stored answer instead of recalculating it.

---

### 4. Choice Logic: When the Item is Too Heavy

```java
        if (w < weight[n - 1]) {
            int maxValue = getMaximumKnapsackValue(w, weight, values, n - 1, arr);
            arr[n][w] = maxValue;
            return maxValue;
        }

```

* **`if (w < weight[n - 1])`**: Checks if the current item's weight (`weight[n - 1]`) is greater than the remaining capacity `w`. *(Note: `n - 1` is used because Java arrays are 0-indexed).*
* If it is too heavy, **we must skip this item**. We call the function again with the same capacity `w` and `n - 1` remaining items.
* **`arr[n][w] = maxValue;`**: Saves the result into the memoization table before returning it.

---

### 5. Choice Logic: When the Item Fits (Include vs. Exclude)

```java
        else {
            // Pick Nth item and add its value in result
            int valueWithNthItem = getMaximumKnapsackValue(w - weight[n - 1], weight, values, n - 1, arr) + values[n - 1];

            // Exclude Nth item and go for n-1 items
            int valueWithoutNthItem = getMaximumKnapsackValue(w, weight, values, n - 1, arr);

            // Get the maximum of both values
            int maxValue = Math.max(valueWithNthItem, valueWithoutNthItem);
            arr[n][w] = maxValue;
            return maxValue;
        }

```

If the item fits inside the remaining capacity (`w >= weight[n - 1]`), we have two choices:

1. **`valueWithNthItem` (Include the item):**
* Subtract the item's weight from capacity (`w - weight[n - 1]`).
* Recursively solve for the remaining `n - 1` items.
* Add this item's profit (`+ values[n - 1]`) to the result.


2. **`valueWithoutNthItem` (Exclude the item):**
* Keep capacity `w` unchanged and recursively solve for the remaining `n - 1` items.


3. **`Math.max(...)`**: Compares both scenarios and picks whichever yields the higher profit.
4. **`arr[n][w] = maxValue;`**: Stores this optimal profit in the DP table `arr` and returns it.

---

### 6. Helper Function to Initialize the DP Table

```java
    int getMaximumKnapsack(int w, int weight[], int values[], int n) {
        // Initialize 2D array of size N + 1 and w + 1 with value -1
        int arr[][] = new int[n + 1][w + 1];
        for (int i = 0; i < n + 1; i++) {
            for (int j = 0; j < w + 1; j++) {
                arr[i][j] = -1;
            }
        }
        return getMaximumKnapsackValue(w, weight, values, n, arr);
    }

```

* **`int arr[][] = new int[n + 1][w + 1];`**: Creates a 2D array of size `(n + 1) × (w + 1)` so it can hold indices from `0` to `n` and `0` to `w`.
* **Nested `for` loops (`i` and `j`)**: Fills every single cell of the 2D array with `-1`. Here, `-1` acts as a flag indicating *"this state has not been calculated yet."*
* **`return getMaximumKnapsackValue(...)`**: Starts the recursive solving process and returns the final answer.

---

### 7. `main` Method (Program Execution Entry Point)

```java
    public static void main(String[] args) {
        Solution solution = new Solution();
        int val[] = new int[] { 80, 110, 135 };
        int wt[] = new int[] { 15, 20, 35 };
        int W = 60;
        int n = val.length;
        int maxValue = solution.getMaximumKnapsack(W, wt, val, n);
        System.out.println("Maximum value that Knapsack can have is : " + maxValue);
    }
}

```

* **`Solution solution = new Solution();`**: Creates an object of the `Solution` class so we can call its non-static methods.
* **`int val[] = ...` & `int wt[] = ...**`: Defines the profits (`80, 110, 135`) and corresponding weights (`15, 20, 35`) for the 3 items.
* **`int W = 60;`**: Sets the maximum weight limit of the knapsack to `60`.
* **`int n = val.length;`**: Automatically sets `n` to `3` (total number of items).
* **`int maxValue = solution.getMaximumKnapsack(...);`**: Calls the helper function and stores the final maximum profit (`245`).
* **`System.out.println(...);`**: Prints the final result to the console.

---

### How It Traces Your Data (`W = 60`, `n = 3`)

| Item | Weight | Value | Decision | Remaining Capacity | Total Value |
| --- | --- | --- | --- | --- | --- |
| **Item 3** | 35 | 135 | **Pick** (`35 ≤ 60`) | `60 - 35 = 25` | `135` |
| **Item 2** | 20 | 110 | **Pick** (`20 ≤ 25`) | `25 - 20 = 5` | `135 + 110 = 245` |
| **Item 1** | 15 | 80 | **Skip** (`15 > 5` — too heavy) | `5` | **`245` (Final)** |
