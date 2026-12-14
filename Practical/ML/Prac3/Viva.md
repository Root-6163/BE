### Viva Questions & Answers: Gradient Descent (ML Assignment 4)

#### **1. What is Gradient Descent, and why is it used in Machine Learning?**

**Gradient Descent** is an iterative first-order optimization algorithm used to find the minimum of a differentiable function. In Machine Learning and Deep Learning, it is used to find the optimal model parameters (weights and biases) that **minimize the cost/loss function**, especially when datasets are too large or complex to solve analytically with closed-form equations.

#### **2. Explain the Gradient Descent update formula.**

$$\theta_{\text{new}} = \theta_{\text{old}} - \alpha \cdot \nabla J(\theta_{\text{old}})$$

---

$\theta_{\text{old}}$: Current parameter value (or current $x$ coordinate).

---

$\alpha$ (Alpha): Learning rate (step size).

---

$\nabla J(\theta_{\text{old}})$: Gradient (first-order partial derivative) of the cost function at the current point, indicating the direction of steepest ascent.

* **Minus sign (`-`):** Ensures we move in the **opposite direction** of the gradient (downhill toward the minimum).

#### **3. Why do we subtract the gradient instead of adding it?**

The gradient vector always points in the direction of **steepest increase (uphill)**.

* **Subtracting the gradient** ($\theta - \alpha \nabla f$) moves downhill to find a **Local Minimum** (**Gradient Descent** — used to minimize error/loss).
* **Adding the gradient** ($\theta + \alpha \nabla f$) moves uphill to find a **Local Maximum** (**Gradient Ascent** — used to maximize log-likelihood or rewards).

#### **4. What happens if the Learning Rate ($\alpha$) is too small vs. too large?**

* **Too Small ($\alpha = 0.00001$):** Steps are microscopic, causing the algorithm to take an excessively long time and thousands of iterations to reach the minimum.
* **Too Large ($\alpha = 1.5$):** Steps overshoot the bottom of the valley, bouncing back and forth across the curve with increasing amplitude until the values **diverge** to infinity (`OverflowError` / `NaN`).
* **Optimal ($\alpha = 0.1$):** Takes large steps when far from the minimum (where the slope is steep) and automatically takes smaller, finer steps as it approaches the minimum (where the slope flattens toward zero).

#### **5. What is the difference between a Local Minimum, a Global Minimum, and a Saddle Point?**

* **Global Minimum:** The absolute lowest point across the entire domain of the function. (Convex functions like $y = (x + 3)^2$ or Linear Regression MSE have only one minimum, which is both local and global).
* **Local Minimum:** The lowest point within a neighboring region, though lower valleys may exist elsewhere (common in non-convex Deep Learning loss landscapes).
* **Saddle Point:** A point where the gradient is zero ($\nabla f = 0$), but it is a minimum along one axis and a maximum along another—causing vanilla gradient descent to stall.

#### **6. How does Gradient Descent know when to stop (Convergence Criteria)?**

1. **Step-size / Precision threshold:** When the change in parameter value falls below a tiny tolerance (`abs(cur_x - prev_x) < 1e-6`).
2. **Gradient threshold:** When the derivative approaches zero (`abs(gradient(cur_x)) < 1e-6`).
3. **Maximum iterations (`max_iters`):** A hard upper cap on loops to prevent infinite execution if the learning rate is poorly tuned.

#### **7. Compare the 3 main types of Gradient Descent.**

| Variant | Data Used per Update | Speed | Convergence Behavior |
| --- | --- | --- | --- |
| **Batch Gradient Descent** | **Entire** training dataset ($N$ rows) | Slow on big data | Smooth, direct path to minimum |
| **Stochastic Gradient Descent (SGD)** | **1 random** sample per step | Very fast updates | Noisy/zig-zag path (helps escape local minima) |
| **Mini-Batch Gradient Descent** | Small batch (e.g., **32 or 64** samples) | Fast & GPU-efficient | Balanced stability and speed (industry standard) |

#### **8. What is the difference between a Loss Function and a Cost Function?**

* **Loss Function:** Measures the error for a **single training example** (e.g., $(y_i - \hat{y}_i)^2$).
* **Cost Function:** The **average** of the loss function across the **entire training dataset** (e.g., Mean Squared Error: $J(\theta) = \frac{1}{2m}\sum_{i=1}^{m} (h_\theta(x_i) - y_i)^2$).

#### **9. Why is Feature Scaling important when running Gradient Descent on real ML datasets?**

If one feature ranges from `0–1` and another ranges from `0–10,000`, the cost function forms a narrow, elongated elliptical bowl. Gradient descent will oscillate wildly back and forth across the steep narrow walls instead of moving straight toward the minimum. Scaling features (`StandardScaler` / `MinMaxScaler`) makes the contours circular so gradient descent converges much faster.

#### **10. How can we improve standard Gradient Descent so it doesn't get stuck in local minima or plateaus?**

* **Momentum:** Adds a fraction of the previous update vector to the current step (like a heavy ball rolling down a hill), helping power through flat regions and small bumps.
* **Adaptive Learning Rate Optimizers:** Algorithms like **Adam (Adaptive Moment Estimation)**, **RMSprop**, and **AdaGrad** automatically adjust the learning rate individually for each parameter during training.
