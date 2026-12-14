Since you already have the line-by-line breakdown of both programs, here is a **deep, plain-English walkthrough** of the **Assignment 3 Python code**—explaining *why* each piece exists, how the data flows inside memory, and what happens at every step.

---

### The Core Idea in One Sentence

Instead of guessing combinations, the program calculates **"profit per 1 kg"** for every item, sorts them from richest to cheapest, and stuffs the bag starting with the richest items until the bag is completely full.

---

### Step 1: Packaging Profit and Weight Together

```python
class Item:
    def __init__(self, profit, weight):
        self.profit = profit
        self.weight = weight

```

**Why we need this:**
When we sort items later, an item's `profit` and `weight` must move together. If you stored profits in one list `[280, 100, 120, 120]` and weights in another `[40, 10, 20, 24]` and sorted only one list, the weights would get mismatched with the wrong profits. Creating an `Item` object binds `profit` and `weight` into a single inseparable unit.

---

### Step 2: The Greedy Sorting Trick

```python
def fractional_knapsack(W, items):
    items.sort(key=lambda x: (x.profit / x.weight), reverse=True)
    total_profit = 0.0

```

**What happens under the hood:**

1. **`lambda x: (x.profit / x.weight)`**: For every item `x` in the list, Python temporarily computes its **value density** (profit per unit weight):
* Item A: $280 / 40 = 7.0$
* Item B: $100 / 10 = 10.0$
* Item C: $120 / 20 = 6.0$
* Item D: $120 / 24 = 5.0$


2. **`reverse=True`**: Python's `.sort()` normally sorts smallest-to-largest (`5, 6, 7, 10`). Setting `reverse=True` flips it to **largest-to-smallest** (`10, 7, 6, 5`), putting **Item B** first and **Item D** last.
3. **`total_profit = 0.0`**: We use `0.0` (a floating-point decimal) instead of integer `0` because fractional items can produce decimal profits (e.g., `33.33`).

---

### Step 3: The Bag-Filling Loop (Two Scenarios)

```python
    for item in items:
        if item.weight <= W:
            # Scenario 1: The whole item fits
            W -= item.weight
            total_profit += item.profit
        else:
            # Scenario 2: Only a piece of the item fits
            fraction = W / item.weight
            total_profit += item.profit * fraction
            break

```

As the `for` loop walks down the sorted list, `W` tracks **how much empty space is left in the bag**:

* **Scenario 1 (`if item.weight <= W`):**
* The item is lighter than (or equal to) the remaining space in the bag.
* We put the **entire item** inside, reduce the remaining space (`W -= item.weight`), and add 100% of its profit (`total_profit += item.profit`).


* **Scenario 2 (`else` — When `item.weight > W`):**
* The whole item won't fit, so we "slice" off just enough to fill the remaining space `W`.
* **`fraction = W / item.weight`**: For example, if `10 kg` of space is left and the item weighs `20 kg`, `fraction` becomes `10 / 20 = 0.5` (half the item).
* **`total_profit += item.profit * fraction`**: We earn half of that item's profit (`120 * 0.5 = 60`).
* **`break`**: Once we take a fraction of an item, the bag has **zero capacity left**. There is no point checking the remaining items in the list, so `break` exits the loop immediately.



---

### Step 4: Reading Inputs and Printing the Answer

```python
if __name__ == "__main__":
    n = int(input("Enter the number of items: "))
    items = []

    for i in range(n):
        profit = float(input(f"Enter profit of item {i + 1}: "))
        weight = float(input(f"Enter weight of item {i + 1}: "))
        items.append(Item(profit, weight))

    W = float(input("Enter the maximum capacity of Knapsack: "))
    max_profit = fractional_knapsack(W, items)
    print(f"Maximum profit in Knapsack = {max_profit}")

```

* **`if __name__ == "__main__":`**: Standard Python entry point—ensures the input prompts only run when you execute this file directly.
* **`items.append(Item(profit, weight))`**: Each iteration of the `for` loop reads one pair of numbers from the keyboard, wraps them inside an `Item(...)` object, and appends that object to the `items` list.
* **`float(...)`**: Used instead of `int(...)` so your program doesn't crash if an examiner enters decimal weights or profits (like `12.5`).

---

### What If the Bag Is Bigger Than ALL Items Combined?

Suppose `W = 500`, and all items together weigh only `94 kg`:

* Every item triggers **Scenario 1 (`if item.weight <= W`)**.
* The `else` block and `break` are never triggered.
* The loop finishes naturally after taking 100% of all items and returns the sum of all profits without any error.
