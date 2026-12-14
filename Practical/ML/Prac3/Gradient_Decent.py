import numpy as np
import matplotlib.pyplot as plt

# 1. Define the objective function: y = (x + 3)^2
def func(x):
    return (x + 3) ** 2

# 2. Define the derivative (gradient) of the function: dy/dx = 2 * (x + 3)
def gradient(x):
    return 2 * (x + 3)

# 3. Gradient Descent Parameters
cur_x = 2.0               # Starting point (x = 2)
learning_rate = 0.1       # Step size (alpha)
precision = 1e-6          # Stopping threshold for step size
max_iters = 1000          # Maximum iterations to prevent infinite loops
previous_step_size = 1.0  # Initial step size tracker
iters = 0                 # Iteration counter

# Lists to store history for plotting
x_history = [cur_x]
y_history = [func(cur_x)]

# 4. Iterative Gradient Descent Loop
print(f"Starting at x = {cur_x}, y = {func(cur_x)}\n")

while previous_step_size > precision and iters < max_iters:
    prev_x = cur_x
    # Update rule: x_new = x_old - learning_rate * gradient(x_old)
    cur_x = cur_x - learning_rate * gradient(prev_x)
    previous_step_size = abs(cur_x - prev_x)
    iters += 1

    x_history.append(cur_x)
    y_history.append(func(cur_x))

    if iters <= 10 or iters % 10 == 0:
        print(f"Iteration {iters:2d}: x = {cur_x:.6f}, y = {func(cur_x):.6f}")

print(f"\nLocal minimum occurs at x = {cur_x:.6f}")
print(f"Minimum value of y = {func(cur_x):.6f} (Converged in {iters} iterations)")

# 5. Visualize the Gradient Descent Path
x_vals = np.linspace(-8, 4, 200)
y_vals = func(x_vals)

plt.figure(figsize=(8, 5))
plt.plot(x_vals, y_vals, label="y = (x + 3)²", color="blue")
plt.scatter(x_history, y_history, color="red", zorder=5, label="Gradient Descent Steps")
plt.plot(x_history, y_history, linestyle="--", color="red", alpha=0.6)
plt.title("Gradient Descent Optimization on y = (x + 3)²")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.grid(True)
plt.show()

