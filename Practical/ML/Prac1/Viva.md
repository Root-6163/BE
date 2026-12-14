### Viva Questions & Answers: Uber Ride Price Prediction (ML Assignment 1)

#### **1. What is the difference between Regression and Classification?**

* **Regression:** Predicts a **continuous numerical value** (e.g., Uber fare price `$14.50`, house price, temperature).
* **Classification:** Predicts a **discrete categorical label** (e.g., Spam vs. Not Spam, Yes vs. No, Disease Positive vs. Negative).

#### **2. Why did we calculate Haversine Distance instead of using raw latitude and longitude directly?**

Linear Regression assumes a straight linear relationship between each feature and `fare_amount`. Raw latitude and longitude coordinates have no linear relationship with price on their own (moving north vs. south doesn't simply add or subtract fare). Converting GPS coordinates into **Haversine distance (in km)** gives the models a direct physical distance feature that strongly correlates (~`0.81`) with fare price.

#### **3. What is the Haversine formula, and why not use simple Euclidean distance?**

* **Euclidean distance** ($\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$) assumes a flat 2D plane.
* **Haversine distance** calculates the shortest great-circle distance between two points on a **sphere** (Earth, radius ≈ 6,371 km) using latitude and longitude in radians, making it geographically accurate.

#### **4. How did you detect and remove outliers in this dataset?**

1. **Visual Detection:** Plotted a **Boxplot** (`sns.boxplot`) to spot points lying beyond the whiskers.
2. **Domain Filtering:** Removed physically impossible values—negative or zero fares, invalid latitudes/longitudes outside `[-90, 90]` and `[-180, 180]`, zero passengers, and `0 km` trips.
3. **Statistical IQR (Interquartile Range) Method:** Calculated $\text{IQR} = Q_3 - Q_1$ and removed values falling outside $[Q_1 - 1.5 \times \text{IQR},\; Q_3 + 1.5 \times \text{IQR}]$.

#### **5. Why are outliers especially harmful to Linear Regression compared to Random Forest?**

* **Linear Regression** minimizes **squared residuals** ($\sum (y_i - \hat{y}_i)^2$). A single extreme outlier (like a `$500` fare for a `2 km` ride) creates a massive squared error that pulls the entire best-fit line toward itself, hurting predictions for normal rides.
* **Random Forest** splits data using threshold rules (e.g., `distance <= 5.2 km`), isolating outliers into small leaf nodes without distorting the rest of the tree.

#### **6. What does the Pearson Correlation Coefficient tell us?**

It measures the strength and direction of a **linear relationship** between two variables on a scale from **$-1$ to $+1$**:

---

$+1$: Perfect positive linear correlation (as distance increases, fare increases).

* **$0$:** No linear correlation.

---

$-1$: Perfect negative linear correlation.

#### **7. Why did Random Forest Regression perform better than Linear Regression on the Uber dataset?**

* **Higher $R^2$ (~0.79 vs. ~0.67)** and **Lower RMSE (~1.90 vs. ~2.38)**.
* Taxi fares are **non-linear**: prices jump during peak rush hours, follow different rates for airport zones/bridges, and depend on combinations of pickup location, time of day, and year. Linear Regression fits a single flat hyperplane, whereas Random Forest captures complex non-linear interactions across multiple decision trees.

#### **8. Explain Bagging (Bootstrap Aggregating) in Random Forest.**

Random Forest trains many Decision Trees in parallel:

1. **Bootstrapping:** Each tree is trained on a random sample of rows drawn **with replacement** from the training set.
2. **Feature Randomness:** At every node split, each tree considers only a random subset of features, keeping trees diverse and uncorrelated.
3. **Aggregation:** For regression, the final prediction is the **average** of all individual trees' predictions, which significantly reduces variance and overfitting.

#### **9. Explain $R^2$ Score, RMSE, and MAE—and how they differ.**

---

$R^2$ (Coefficient of Determination): Explains what percentage of variance in `fare_amount` is captured by the model ($0$ to $1$; higher is better).

* **RMSE (Root Mean Squared Error):** $\sqrt{\frac{1}{n}\sum (y_i - \hat{y}_i)^2}$. Expressed in the target's units (dollars). Because errors are squared before averaging, RMSE **penalizes large errors much more heavily**.
* **MAE (Mean Absolute Error):** $\frac{1}{n}\sum \vert{}y_i - \hat{y}_i\vert{}$. Measures the average dollar mistake linearly without extra penalty for large errors.

#### **10. Why do we split data into Training and Testing sets (`test_size=0.2`), and what does `random_state=42` do?**

* **Train-Test Split (80% / 20%):** Evaluates how well the model generalizes to **unseen real-world data** rather than memorizing the training data (**overfitting**).
* **`random_state=42`:** Fixes the random number generator seed so the exact same 80/20 split is produced every time the code runs, ensuring reproducible results when comparing models.
