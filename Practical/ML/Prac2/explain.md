Here is a **step-by-step explanation** of the Email Spam Classification Python code, breaking down how the data flows from raw CSV to model comparison.

---

### 1. Importing Libraries & Loading the Dataset

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

```

* **`pandas` & `numpy**`: Load `emails.csv` and manipulate high-dimensional numerical tables (5,172 rows × 3,002 columns).
* **`StandardScaler`**: Standardizes feature values so large word counts do not dominate distance calculations.
* **`KNeighborsClassifier` & `SVC**`: The two classification algorithms from `scikit-learn` (`SVC` = Support Vector Classifier).
* **`accuracy_score`, `confusion_matrix`, `classification_report**`: Metrics used to measure how many spam and non-spam emails were classified accurately.

---

### 2. Data Pre-processing & Feature Scaling

```python
df = pd.read_csv("emails.csv")
df = df.dropna()

X = df.drop(['Email No.', 'Prediction'], axis=1, errors='ignore')
y = df['Prediction']  # 0 = Not Spam (Normal), 1 = Spam (Abnormal)

```

* **`X` (Features):** Contains **3,000 columns**, where each column represents a common English word (like *"free"*, *"win"*, *"meeting"*) and its cell value is the frequency count of that word in a given email.
* **`Email No.` is dropped:** It is a text label (`"Email 1"`, `"Email 2"`) that carries no predictive meaning and would cause a `ValueError` in mathematical models.
* **`y` (Target):** Contains binary labels (`0` = Not Spam, `1` = Spam).

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

```

* **`stratify=y`**: Because the dataset is imbalanced (~71% Not Spam vs. ~29% Spam), `stratify=y` ensures both the 80% training set and 20% test set preserve the exact same 71:29 spam ratio.

```python
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

```

* **Why `StandardScaler` is mandatory here:**
* Both **KNN** (which calculates Euclidean distance between points) and **SVM** (which maximizes geometric margin) are sensitive to feature scale.
* `StandardScaler` transforms every word-count column to have **mean = 0** and **standard deviation = 1** ($z = \frac{x - \mu}{\sigma}$).
* **Crucial Detail (`fit_transform` vs. `transform`):** We call `fit_transform()` *only* on `X_train` so the scaler learns the mean and standard deviation strictly from training data, then apply `transform()` to `X_test` to prevent **data leakage**.



---

### 3. Training & Predicting with KNN

```python
knn_model = KNeighborsClassifier(n_neighbors=5, metric='euclidean')
knn_model.fit(X_train_scaled, y_train)
y_pred_knn = knn_model.predict(X_test_scaled)

```

* **`n_neighbors=5`**: Looks at the **5 closest training emails** in 3,000-dimensional space using straight-line `euclidean` distance. An odd number (`5`) avoids tie votes in binary classification.
* **`.fit()`**: Because KNN is a **lazy learner**, `.fit()` does no heavy math—it simply memorizes `X_train_scaled` and `y_train`.
* **`.predict()`**: For each test email, computes its distance to all 4,137 training emails, finds the 5 nearest neighbors, and assigns the majority class (`0` or `1`).

---

### 4. Training & Predicting with SVM

```python
svm_model = SVC(kernel='rbf', C=1.0, random_state=42)
svm_model.fit(X_train_scaled, y_train)
y_pred_svm = svm_model.predict(X_test_scaled)

```

* **`kernel='rbf'` (Radial Basis Function):** Maps the 3,000 word features into a higher-dimensional space where spam and non-spam emails can be separated cleanly even if their boundary is curved/non-linear.
* **`C=1.0`**: Controls the **soft margin** trade-off—balancing a wide, smooth decision boundary against minimizing misclassified training emails.
* **`.fit()` & `.predict()**`: Unlike KNN, SVM does its heavy optimization during `.fit()` to locate the **Support Vectors** (borderline emails), making `.predict()` fast.

---

### 5. Evaluating & Visualizing Performance

```python
acc = accuracy_score(y_true, y_pred)
cm = confusion_matrix(y_true, y_pred)
print(classification_report(y_true, y_pred, target_names=['Not Spam (0)', 'Spam (1)']))

```

* **`confusion_matrix(y_true, y_pred)`**: Produces a $2 \times 2$ grid showing:
* **True Negatives (Top-Left):** Normal emails correctly classified as `Not Spam`.
* **False Positives (Top-Right):** Normal emails wrongly flagged as `Spam` *(worst mistake in real email filters)*.
* **False Negatives (Bottom-Left):** Spam emails that slipped into the inbox as `Not Spam`.
* **True Positives (Bottom-Right):** Spam emails correctly caught as `Spam`.


* **`classification_report`**: Automatically computes **Precision** (when the model predicts Spam, how often is it right?), **Recall** (out of all actual Spam emails, how many did it catch?), and **F1-Score** (harmonic mean of Precision and Recall).
* **`sns.heatmap(...)`**: Plots both confusion matrices side by side so you can visually compare how many fewer false positives SVM makes (`10`) compared to KNN (`137`).
