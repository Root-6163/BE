### Overview of the Program

This program implements **Gradient Descent**, an iterative optimization algorithm, to find the lowest point (local minimum) of the mathematical curve $y = (x + 3)^2$.

Think of it like standing on the side of a smooth bowl at $x = 2$ while blindfolded: you feel the steepness of the ground under your feet (the **gradient**), and you take steps downhill (opposite to the slope) until the ground becomes flat at the very bottom ($x = -3$).

---

### Step-by-Step Line Explanation

#### **1. Importing Libraries**

```python
import numpy as np
import matplotlib.pyplot as plt

```

* **`numpy`**: Used to generate evenly spaced numbers (`np.linspace`) so we can draw a smooth curve at the end.
* **`matplotlib.pyplot`**: Used to plot the parabola and visually trace the steps the algorithm took to reach the bottom.

---

#### **2. Defining the Function and Its Derivative**

```python
# 1. Define the objective function: y = (x + 3)^2
def func(x):
    return (x + 3) ** 2

# 2. Define the derivative (gradient) of the function: dy/dx = 2 * (x + 3)
def gradient(x):
    return 2 * (x + 3)

```

* **`func(x)`**: Represents the parabola we want to minimize. For any input $x$, it returns $y = (x + 3)^2$.
* **`gradient(x)`**: Computes the **first-order derivative** $\frac{dy}{dx} = 2(x + 3)$ using the chain rule.
* **Why it matters:** The derivative tells us two things at any point $x$:
1. **Direction:** Whether the curve slopes upward ($+$) or downward ($-$).
2. **Steepness:** How far we are from the flat bottom (at the minimum $x = -3$, the slope becomes $2(-3 + 3) = 0$).





---

#### **3. Setting Up Gradient Descent Hyperparameters**

```python
cur_x = 2.0               # Starting point (x = 2)
learning_rate = 0.1       # Step size (alpha)
precision = 1e-6          # Stopping threshold for step size
max_iters = 1000          # Maximum iterations to prevent infinite loops
previous_step_size = 1.0  # Initial step size tracker
iters = 0                 # Iteration counter

```

* **`cur_x = 2.0`**: The arbitrary starting coordinate given in your problem statement ($y = (2 + 3)^2 = 25$).
* **`learning_rate = 0.1` ($\alpha$)**: Controls how big a step we take in each iteration.
* If $\alpha$ is too tiny (e.g., `0.0001`), it takes thousands of steps.
* If $\alpha$ is too large (e.g., `1.1`), it jumps completely over the valley and diverges.


* **`precision = 1e-6` (`0.000001`)**: Our stopping criterion. Once the change in $x$ between two steps is smaller than `0.000001`, we consider the algorithm converged.
* **`max_iters = 1000`**: A safety guard that prevents an infinite `while` loop if someone accidentally sets a bad learning rate that causes divergence.
* **`previous_step_size = 1.0`**: Initialized to `1.0` simply so the `while` loop condition (`previous_step_size > precision`) starts as `True` on the first run.

---

#### **4. Tracking History for the Graph**

```python
x_history = [cur_x]
y_history = [func(cur_x)]

```

* Creates two Python lists initialized with our starting point `(2.0, 25.0)`. Every time `cur_x` moves, we record the new `(x, y)` coordinates so we can plot every jump later.

---

#### **5. The Core Optimization Loop**

```python
while previous_step_size > precision and iters < max_iters:
    prev_x = cur_x
    cur_x = cur_x - learning_rate * gradient(prev_x)
    previous_step_size = abs(cur_x - prev_x)
    iters += 1

```

This loop repeats until either the step size becomes tiny (`<= 1e-6`) or we hit `1000` iterations:

1. **`prev_x = cur_x`**: Saves our current position before moving.
2. **`cur_x = cur_x - learning_rate * gradient(prev_x)`**: The **Gradient Descent Update Formula** ($x_{\text{new}} = x_{\text{old}} - \alpha \cdot f'(x_{\text{old}})$).
* **Iteration 1 trace:** At $x = 2.0$, $\text{gradient}(2.0) = 2(2 + 3) = +10$. Subtracting $0.1 \times 10 = 1.0$ moves `cur_x` from `2.0` to **`1.0`**.
* **Iteration 2 trace:** At $x = 1.0$, $\text{gradient}(1.0) = 2(1 + 3) = +8$. Subtracting $0.1 \times 8 = 0.8$ moves `cur_x` from `1.0` to **`0.2`**.
* Notice how the steps automatically shrink (`1.0 → 0.8 → 0.64 → ...`) as the slope flattens near $x = -3$.


3. **`previous_step_size = abs(cur_x - prev_x)`**: Calculates how far $x$ moved during this iteration.
4. **`iters += 1`**: Increments the step counter.

```python
    x_history.append(cur_x)
    y_history.append(func(cur_x))

    if iters <= 10 or iters % 10 == 0:
        print(f"Iteration {iters:2d}: x = {cur_x:.6f}, y = {func(cur_x):.6f}")

```

* Saves the updated coordinates to our history lists and prints progress for the first 10 steps and every 10th step thereafter so the terminal output stays clean and readable.

---

#### **6. Printing Final Results & Plotting the Curve**

```python
print(f"\nLocal minimum occurs at x = {cur_x:.6f}")
print(f"Minimum value of y = {func(cur_x):.6f} (Converged in {iters} iterations)")

```

* Prints the final converged value (`x = -2.999996`, `y = 0.000000`), matching the exact mathematical minimum $x = -3, y = 0$.

```python
x_vals = np.linspace(-8, 4, 200)
y_vals = func(x_vals)

plt.figure(figsize=(8, 5))
plt.plot(x_vals, y_vals, label="y = (x + 3)²", color="blue")
plt.scatter(x_history, y_history, color="red", zorder=5, label="Gradient Descent Steps")
plt.plot(x_history, y_history, linestyle="--", color="red", alpha=0.6)
...
plt.show()

```

* **`np.linspace(-8, 4, 200)`**: Generates 200 points between `-8` and `4` to draw the smooth blue parabola.
* **`plt.scatter(...)` & `plt.plot(...)**`: Plots red dots connected by a dashed line along the curve, visually demonstrating how gradient descent takes large initial leaps down the steep side and tiny steps as it settles at the bottom.
