### Viva Questions & Answers: Diabetes Classification using KNN (ML Assignment 5)

#### **1. Why did we replace `0` values with the median in `Glucose`, `BloodPressure`, `SkinThickness`, `Insulin`, and `BMI`?**

* In the Pima Indians Diabetes dataset (`diabetes.csv`), missing clinical readings were recorded as `0`. Biologically, a living person cannot have `0` blood pressure, `0` glucose, or `0` BMI.
* Replacing those `0`s with `NaN` and imputing the **median** prevents artificial zero-clusters from skewing Euclidean distance calculations in KNN. We used the **median** instead of the mean because medical variables like `Insulin` contain extreme high outliers that would distort the mean.
* We did **not** replace `0` in `Pregnancies` because `0` pregnancies is a valid biological value.

#### **2. What is the difference between General (Uniform) KNN and Distance-Weighted KNN?**

* **General KNN (`weights='uniform'`):** Every one of the $K$ nearest neighbors gets an **equal vote of 1**, regardless of whether a neighbor is `0.1` units away or `5.0` units away.
* **Distance-Weighted KNN (`weights='distance'`):** Closer neighbors are given **higher voting weight** (typically inverse distance $w_i = \frac{1}{d_i}$) than farther neighbors, reducing the influence of distant points near the boundary.

#### **3. Why is KNN called a "Non-Parametric" and "Lazy" learning algorithm?**

* **Non-Parametric:** It makes **no assumptions** about the underlying probability distribution of the data (e.g., it does not assume data follows a Normal/Gaussian distribution or is linearly separable).
* **Lazy Learner:** It does not learn a mathematical equation or weight vector during `.fit()`. Instead, it stores the entire training dataset in memory and delays all distance computations until `.predict()` is called.

#### **4. Why is feature scaling (`StandardScaler`) critical before running KNN?**

* KNN relies on distance metrics like **Euclidean Distance** ($\sqrt{\sum (x_i - y_i)^2}$).
* In `diabetes.csv`, `Insulin` ranges from `14` to `846`, whereas `DiabetesPedigreeFunction` ranges from `0.08` to `2.42`. Without scaling, `Insulin` completely dominates the distance calculation while smaller-scale features have almost zero impact. `StandardScaler` standardizes every column to $\mu = 0$ and $\sigma = 1$.

#### **5. How does the choice of $K$ affect Bias and Variance in KNN?**

* **Small $K$ (e.g., $K = 1$):** **Low Bias, High Variance** — decision boundary becomes overly complex and sensitive to noisy outliers (**overfitting**).
* **Large $K$ (e.g., $K = 51$):** **High Bias, Low Variance** — decision boundary becomes overly smooth and may ignore local patterns or minority classes (**underfitting**).
* **Odd $K$ (e.g., $K = 5$):** Prevents tie votes in binary classification (`0` vs. `1`). Optimal $K$ is typically selected using cross-validation or $\sqrt{N}$ heuristic.

#### **6. Compare Euclidean, Manhattan, and Minkowski distances.**

* **Euclidean Distance ($p = 2$):** Straight-line distance between two points: $d(P, Q) = \sqrt{\sum_{i=1}^{n} (p_i - q_i)^2}$.
* **Manhattan Distance ($p = 1$):** Sum of absolute differences along axes (city-block distance): $d(P, Q) = \sum_{i=1}^{n} \vert{}p_i - q_i\vert{}$. Preferred in higher dimensions or when grid movement applies.
* **Minkowski Distance:** Generalization of both: $d(P, Q) = \left(\sum_{i=1}^{n} \vert{}p_i - q_i\vert{}^p\right)^{1/p}$.

#### **7. In medical diagnosis (like Diabetes Prediction), which is worse: a False Positive or a False Negative?**

* **False Negative ($FN$):** A patient actually has diabetes (`Actual = 1`), but the model predicts they are healthy (`Predicted = 0`). **This is much worse** in medical screening because the patient goes undiagnosed and untreated.
* **False Positive ($FP$):** A healthy patient is flagged as diabetic (`Predicted = 1`), which simply leads to a follow-up confirmatory lab test.
* Therefore, maximizing **Recall** ($\frac{TP}{TP + FN}$) is especially important in medical diagnosis.

#### **8. What is the Time and Space Complexity of KNN during Training vs. Prediction?**

* **Training Phase:** Time = **$O(1)$**, Space = **$O(N \times d)$** (storing $N$ training samples with $d$ features).
* **Prediction Phase (for 1 test point):** Time = **$O(N \times d)$** to compute distances to all $N$ training points across $d$ features, plus $O(N \log K)$ to find the $K$ smallest distances. Data structures like **KD-Trees** or **Ball Trees** can speed up search in low dimensions.

#### **9. What is the "Curse of Dimensionality" in KNN?**

As the number of features ($d$) grows very large, data points become sparse in high-dimensional space, and the distances between the nearest neighbor and the farthest neighbor become nearly identical. Because "closeness" loses meaning, KNN's accuracy degrades unless dimensionality reduction (like **PCA**) or feature selection is applied.

#### **10. Why do we fit `StandardScaler` only on `X_train` (`fit_transform`) and not on the entire dataset before splitting?**

Calling `fit_transform` on the whole dataset before `train_test_split` causes **data leakage**—information about the test set's mean and standard deviation leaks into the training process, giving artificially optimistic evaluation scores that do not reflect real-world performance on unseen patients.
