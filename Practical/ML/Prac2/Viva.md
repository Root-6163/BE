### Viva Questions & Answers: Email Spam Classification (ML Assignment 2)

#### **1. What is the difference between Eager Learning (SVM) and Lazy Learning (KNN)?**

* **Lazy Learning (KNN):** Does **not** build a mathematical model during the training phase (`.fit()` simply stores the dataset in memory). All distance calculations happen during **testing/prediction**, making training instant ($O(1)$) but prediction slow ($O(N \times d)$) and memory-heavy.
* **Eager Learning (SVM):** Builds an explicit decision boundary (hyperplane) during the **training phase** using optimization. Training takes longer, but once trained, it discards non-support vectors and makes predictions rapidly.

#### **2. What are Support Vectors in SVM?**

**Support Vectors** are the critical training data points lying closest to the separating hyperplane (on or inside the margin boundaries). They are the *only* points that determine the position and orientation of the decision boundary—if you delete all other non-support vector points and retrain, the hyperplane stays identical.

#### **3. What is the Kernel Trick in SVM, and why did we use `kernel='rbf'`?**

When data is not linearly separable in its original space, the **Kernel Trick** implicitly projects the data into a higher-dimensional feature space where a linear hyperplane can separate the classes—without explicitly computing the expensive high-dimensional coordinates.

* **`rbf` (Radial Basis Function / Gaussian Kernel):** Measures similarity based on distance between points ($K(x, x') = \exp(-\gamma \Vert{}x - x'\Vert{}^2)$), allowing SVM to form smooth, non-linear decision boundaries. Other common kernels include `linear`, `poly` (polynomial), and `sigmoid`.

#### **4. Why did SVM (~93.8%) outperform KNN (~83.5%) on the `emails.csv` dataset?**

1. **Curse of Dimensionality:** `emails.csv` has **3,000 word features**. In high-dimensional spaces, Euclidean distances between all points become nearly equal, making KNN's "nearest neighbor" measure noisy and less meaningful.
2. **Irrelevant Features:** Many of the 3,000 words appear rarely or equally in both spam and normal emails. KNN gives equal weight to all 3,000 dimensions, whereas SVM automatically assigns near-zero weight to uninformative features and focuses on discriminative spam keywords.

#### **5. Why is `StandardScaler` necessary before training KNN and SVM?**

* **KNN** relies on Euclidean distance ($\sqrt{\sum (x_i - y_i)^2}$). If one common word (like *"the"*) ranges from `0` to `50` while a strong spam word (like *"lottery"*) ranges from `0` to `2`, *"the"* would completely dominate the distance calculation.
* **SVM** maximizes the geometric margin width; unscaled features distort the margin shape and slow down convergence.
* **Why `fit_transform` on `X_train` and `transform` on `X_test`?** To prevent **data leakage**—test set statistics (mean/variance) must never influence training preprocessing.

#### **6. How do you choose the value of $K$ in KNN, and why pick an odd number?**

* **Small $K$ (e.g., $K = 1$):** Low bias, high variance—very sensitive to noisy outliers (**overfitting**).
* **Large $K$ (e.g., $K = 51$):** Smooths out noise but may blur class boundaries (**underfitting**).
* **Odd $K$ (e.g., $K = 3, 5, 7$):** Prevents **tie votes** when classifying binary classes (`0` vs. `1`). Usually chosen via cross-validation or $\sqrt{N}$ heuristic.

#### **7. Explain the Confusion Matrix terms (TP, TN, FP, FN) in the context of Spam Detection.**

* **True Positive (TP):** Spam email correctly predicted as **Spam (`1`)**.
* **True Negative (TN):** Normal email correctly predicted as **Not Spam (`0`)**.
* **False Positive (FP — Type I Error):** Normal (important) email wrongly predicted as **Spam (`1`)**. *(Most costly error in email filtering because the user misses legitimate emails).*
* **False Negative (FN — Type II Error):** Spam email wrongly predicted as **Not Spam (`0`)** (lands in the inbox).

#### **8. In Email Spam Detection, which metric matters more: Precision or Recall?**

* **High Precision** ($\frac{TP}{TP + FP}$) is critical because we must minimize **False Positives**—users tolerate an occasional spam email in their inbox far more than having an important work or bank email wrongly sent to the Spam folder.
* **Recall** ($\frac{TP}{TP + FN}$) measures what percentage of all actual spam emails were successfully caught.
* **F1-Score** ($\frac{2 \times \text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}}$) provides the harmonic mean balancing both.

#### **9. Why is Accuracy alone misleading on imbalanced datasets, and what did `stratify=y` do?**

If a dataset has 90% Normal emails and 10% Spam, a dummy model that predicts *"Not Spam"* for every email still achieves **90% accuracy** while catching **0% of spam**. That is why we examine **Precision, Recall, and F1-Score** alongside Accuracy.

* **`stratify=y`** ensures `train_test_split` maintains the exact same proportion of Spam (`29%`) and Not Spam (`71%`) in both training and testing sets.

#### **10. What do the hyperparameters `C` and `gamma` control in SVM?**

* **`C` (Regularization / Soft Margin penalty):**
* **High `C`:** Strict penalty for misclassifications → narrower margin, fits training data tightly (risk of overfitting).
* **Low `C`:** Allows more margin violations → wider, smoother decision boundary (better generalization on noisy data).


* **`gamma` (RBF Kernel influence radius):**
* **High `gamma`:** Each training point has a very close reach → complex, wiggly boundary around individual points (overfitting).
* **Low `gamma`:** Each point has a far-reaching influence → smoother, broader decision boundary.
