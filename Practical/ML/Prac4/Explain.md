### Step-by-Step Explanation of the Diabetes KNN Code

This program predicts whether a patient has diabetes (`Outcome = 1`) or not (`Outcome = 0`) using the **K-Nearest Neighbors (KNN)** algorithm, and evaluates the model using standard classification metrics.

---

### 1. Importing Required Libraries

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    classification_report
)

```

* **`pandas` & `numpy**`: Load `diabetes.csv` and handle invalid zero entries.
* **`StandardScaler`**: Normalizes medical features (such as Glucose, Insulin, Age, and BMI) onto the same numerical scale.
* **`KNeighborsClassifier`**: The KNN classification model from `scikit-learn`.
* **`sklearn.metrics`**: Functions that compute the confusion matrix, accuracy, precision, and recall.

---

### 2. Data Cleaning & Pre-processing

```python
df = pd.read_csv("diabetes.csv")

zero_not_accepted = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']
for col in zero_not_accepted:
    df[col] = df[col].replace(0, np.nan)
    df[col] = df[col].fillna(df[col].median())

```

* **Why replace `0` with the median?**
* In `diabetes.csv`, missing medical measurements were recorded as `0`. However, a living patient cannot have `0` blood pressure, `0` glucose, or `0` BMI.
* Leaving those `0`s intact would distort the Euclidean distance calculations in KNN. Replacing `0` with `NaN` and filling them with the **column median** cleans the dataset without skewing it with extreme values.
* *(Note: `Pregnancies` and `DiabetesPedigreeFunction` are excluded from this list because `0` pregnancies is a valid biological value).*



---

### 3. Splitting Data & Feature Scaling

```python
X = df.drop('Outcome', axis=1)
y = df['Outcome']  # 0 = Non-Diabetic, 1 = Diabetic

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

```

* **`X` (8 Medical Features):** `Pregnancies`, `Glucose`, `BloodPressure`, `SkinThickness`, `Insulin`, `BMI`, `DiabetesPedigreeFunction`, and `Age`.
* **`y` (Target):** `0` (Non-Diabetic) or `1` (Diabetic).
* **`stratify=y`**: Keeps the exact same ratio of diabetic (~35%) to non-diabetic (~65%) patients in both the 80% training set (`614` rows) and 20% test set (`154` rows).

```python
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

```

* **Why `StandardScaler` is mandatory for KNN:**
* Features have vastly different ranges—`Insulin` goes up to `846`, while `DiabetesPedigreeFunction` is between `0.07` and `2.42`.
* Without scaling, `Insulin` alone would dominate the Euclidean distance formula $\sqrt{\sum (x_i - y_i)^2}$, making smaller-scale features irrelevant.
* `StandardScaler` centers every feature to **mean = 0** and **standard deviation = 1** so all 8 medical parameters contribute fairly.



---

### 4. Training & Predicting with KNN

```python
knn = KNeighborsClassifier(n_neighbors=5, metric='euclidean', weights='uniform')
knn.fit(X_train_scaled, y_train)
y_pred = knn.predict(X_test_scaled)

```

* **`n_neighbors=5`**: Finds the **5 closest patients** in 8-dimensional space to each test patient. Using an odd number (`5`) prevents tie votes between class `0` and class `1`.
* **`metric='euclidean'`**: Uses standard straight-line distance to measure similarity between patients.
* **`weights='uniform'`**: Gives each of the 5 nearest neighbors 1 equal vote (`weights='distance'` would give closer neighbors a heavier vote).
* **`.fit()` & `.predict()**`: `.fit()` stores the scaled training records, and `.predict()` classifies each of the 154 test patients by majority vote.

---

### 5. Computing & Plotting Evaluation Metrics

```python
cm = confusion_matrix(y_test, y_pred)
accuracy = accuracy_score(y_test, y_pred)
error_rate = 1 - accuracy
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)

```

* **`confusion_matrix`**: Builds the $2 \times 2$ matrix of `[[TN, FP], [FN, TP]]`.
* **`accuracy_score`**: Fraction of all 154 test patients classified correctly (`~75.32%`).
* **`error_rate`**: Fraction of all test patients misclassified (`1 - accuracy ≈ 24.68%`).
* **`precision_score`**: Out of all patients the model flagged as diabetic (`TP + FP`), what fraction truly had diabetes (`~66.00%`).
* **`recall_score`**: Out of all patients who actually had diabetes (`TP + FN`), what fraction the model caught (`~61.11%`).
* **`sns.heatmap(...)`**: Draws a visual color-coded grid of the confusion matrix so the counts of true and false predictions are easy to read during your practical demo.
