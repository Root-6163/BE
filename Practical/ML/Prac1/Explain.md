Here is a **step-by-step explanation** of the Uber Ride Price Prediction Python code, organized across the 5 tasks required by your assignment.

---

### 1. Importing Libraries & Pre-processing the Dataset

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

```

* **`pandas` & `numpy**`: Used for loading CSV data into DataFrames, cleaning rows, and performing vectorized math operations.
* **`matplotlib` & `seaborn**`: Used to plot boxplots (for outliers) and correlation heatmaps.
* **`scikit-learn` (`sklearn`)**: Provides `train_test_split`, both regression models (`LinearRegression`, `RandomForestRegressor`), and evaluation metrics (`r2_score`, `mean_squared_error`).

```python
df = pd.read_csv("uber.csv")
df = df.drop(['Unnamed: 0', 'key'], axis=1, errors='ignore')
df = df.dropna()

```

* **`df.drop(...)`**: Removes `Unnamed: 0` (row index) and `key` (unique string ID) because they have zero predictive value for ride fare.
* **`df.dropna()`**: Removes rows containing missing (`NaN`) coordinates so the models do not crash during training.

```python
df['pickup_datetime'] = pd.to_datetime(df['pickup_datetime'], errors='coerce')
df['hour'] = df['pickup_datetime'].dt.hour
df['day'] = df['pickup_datetime'].dt.day
df['month'] = df['pickup_datetime'].dt.month
df['year'] = df['pickup_datetime'].dt.year
df['dayofweek'] = df['pickup_datetime'].dt.dayofweek
df = df.drop('pickup_datetime', axis=1)

```

* **Feature Extraction from Timestamp:** Machine learning models cannot directly process raw timestamp strings like `"2015-05-07 19:52:06 UTC"`. Converting it to a `datetime` object allows us to extract meaningful numeric patterns—such as **rush hour (`hour`)**, **weekday vs. weekend (`dayofweek`)**, and **yearly inflation (`year`)**—before dropping the original string column.

```python
def haversine(lon1, lat1, lon2, lat2):
    lon1, lat1, lon2, lat2 = map(np.radians, [lon1, lat1, lon2, lat2])
    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = np.sin(dlat / 2.0)**2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon / 2.0)**2
    c = 2 * np.arcsin(np.sqrt(a))
    return 6371 * c

```

* **Haversine Formula:** Raw GPS coordinates alone do not tell Linear Regression how far a trip is. The Haversine formula accounts for Earth's curvature (radius `6371 km`) to compute the exact straight-line distance in kilometers between pickup and drop-off points.

---

### 2. Identifying and Removing Outliers

```python
sns.boxplot(x=df['fare_amount'])

```

* **`sns.boxplot(...)`**: Visually highlights extreme values (points extending past the whiskers) in `fare_amount`.

```python
df = df[
    (df['fare_amount'] > 0) & (df['fare_amount'] <= 100) &
    (df['pickup_latitude'].between(-90, 90)) & ...
    (df['passenger_count'] > 0) & (df['passenger_count'] <= 6) &
    (df['distance_km'] > 0) & (df['distance_km'] <= 100)
]

```

* **Domain Filtering:** Removes impossible real-world records present in the raw Uber dataset—such as negative fares (`-$52`), `0` passengers, `0 km` rides, or invalid GPS coordinates (like latitude `400°`).

```python
Q1 = df['fare_amount'].quantile(0.25)
Q3 = df['fare_amount'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
df = df[(df['fare_amount'] >= lower_bound) & (df['fare_amount'] <= upper_bound)]

```

* **IQR (Interquartile Range) Method:**
* `Q1` is the 25th percentile and `Q3` is the 75th percentile.
* `IQR = Q3 - Q1` captures the middle 50% of fares.
* Any fare outside `[Q1 - 1.5×IQR, Q3 + 1.5×IQR]` is flagged as a statistical outlier and removed so extreme fares do not skew the Linear Regression line.



---

### 3. Checking Feature Correlation

```python
corr_matrix = df.corr()
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f")

```

* **`df.corr()`**: Computes the **Pearson correlation coefficient** ($-1$ to $+1$) between every pair of numeric columns.
* `distance_km` shows a strong positive correlation (~`0.81`) with `fare_amount`, proving it is the strongest predictor of price.
* **`sns.heatmap(...)`**: Displays the correlation matrix as a color-coded grid with rounded 2-decimal values (`fmt=".2f"`).

---

### 4. Splitting Data & Training Regression Models

```python
X = df.drop('fare_amount', axis=1)
y = df['fare_amount']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

```

* **`X` (Features) & `y` (Target):** Separates input predictors (`distance_km`, `hour`, `year`, coordinates, etc.) from the target variable (`fare_amount`).
* **`train_test_split(..., test_size=0.2, random_state=42)`**: Splits 80% of the data for training and holds out 20% for unbiased testing. `random_state=42` ensures the exact same split every time you run the script.

```python
lr_model = LinearRegression()
lr_model.fit(X_train, y_train)
y_pred_lr = lr_model.predict(X_test)

```

* **Linear Regression:** `.fit()` finds the optimal weights ($\theta_1, \theta_2 \dots$) minimizing squared error on `X_train`, and `.predict()` estimates fares on unseen `X_test`.

```python
rf_model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
rf_model.fit(X_train, y_train)
y_pred_rf = rf_model.predict(X_test)

```

* **Random Forest Regression:**
* `n_estimators=100`: Builds an ensemble of **100 decision trees**.
* `n_jobs=-1`: Uses all available CPU cores in parallel to speed up training.
* `.predict()` averages the fare predictions across all 100 trees.



---

### 5. Evaluating and Comparing the Models

```python
r2 = r2_score(y_true, y_pred)
rmse = np.sqrt(mean_squared_error(y_true, y_pred))
mae = mean_absolute_error(y_true, y_pred)

```

* **`r2_score`**: Measures how much of the fare variance the model explains (closer to `1.0` = better fit).
* **`rmse`**: Takes the square root of `mean_squared_error` so the error is expressed directly in **dollars** (penalizes large prediction mistakes heavily).
* **`mae`**: Computes the average absolute dollar error across all test rides.
