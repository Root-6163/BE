import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

# ==========================================
# 1. PRE-PROCESS THE DATASET
# ==========================================
df = pd.read_csv("uber.csv")
print("Initial Shape:", df.shape)
print(df.head())

# Drop irrelevant columns
df = df.drop(['Unnamed: 0', 'key'], axis=1, errors='ignore')

# Check and drop missing values
print("\nMissing Values:\n", df.isnull().sum())
df = df.dropna()

# Convert pickup_datetime to datetime object and extract time features
df['pickup_datetime'] = pd.to_datetime(df['pickup_datetime'], errors='coerce')
df = df.dropna(subset=['pickup_datetime'])

df['hour'] = df['pickup_datetime'].dt.hour
df['day'] = df['pickup_datetime'].dt.day
df['month'] = df['pickup_datetime'].dt.month
df['year'] = df['pickup_datetime'].dt.year
df['dayofweek'] = df['pickup_datetime'].dt.dayofweek
df = df.drop('pickup_datetime', axis=1)

# Calculate Haversine Distance (in km) between pickup and dropoff coordinates
def haversine(lon1, lat1, lon2, lat2):
    lon1, lat1, lon2, lat2 = map(np.radians, [lon1, lat1, lon2, lat2])
    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = np.sin(dlat / 2.0)**2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon / 2.0)**2
    c = 2 * np.arcsin(np.sqrt(a))
    km = 6371 * c
    return km

df['distance_km'] = haversine(
    df['pickup_longitude'], df['pickup_latitude'],
    df['dropoff_longitude'], df['dropoff_latitude']
)

# ==========================================
# 2. IDENTIFY AND REMOVE OUTLIERS
# ==========================================
# Visualize outliers before cleaning
plt.figure(figsize=(8, 4))
sns.boxplot(x=df['fare_amount'])
plt.title("Fare Amount Outliers (Before Cleaning)")
plt.show()

# Remove invalid geographic coordinates, zero/negative fares, and extreme values
df = df[
    (df['fare_amount'] > 0) & (df['fare_amount'] <= 100) &
    (df['pickup_latitude'].between(-90, 90)) &
    (df['dropoff_latitude'].between(-90, 90)) &
    (df['pickup_longitude'].between(-180, 180)) &
    (df['dropoff_longitude'].between(-180, 180)) &
    (df['passenger_count'] > 0) & (df['passenger_count'] <= 6) &
    (df['distance_km'] > 0) & (df['distance_km'] <= 100)
]

# IQR (Interquartile Range) Outlier Removal on fare_amount
Q1 = df['fare_amount'].quantile(0.25)
Q3 = df['fare_amount'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

df = df[(df['fare_amount'] >= lower_bound) & (df['fare_amount'] <= upper_bound)]
print("\nShape after Outlier Removal:", df.shape)

# ==========================================
# 3. CHECK CORRELATION
# ==========================================
corr_matrix = df.corr()
print("\nCorrelation with fare_amount:\n", corr_matrix['fare_amount'].sort_values(ascending=False))

plt.figure(figsize=(10, 6))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title("Feature Correlation Heatmap")
plt.show()

# ==========================================
# 4. IMPLEMENT LINEAR & RANDOM FOREST REGRESSION
# ==========================================
X = df.drop('fare_amount', axis=1)
y = df['fare_amount']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model 1: Linear Regression
lr_model = LinearRegression()
lr_model.fit(X_train, y_train)
y_pred_lr = lr_model.predict(X_test)

# Model 2: Random Forest Regression
rf_model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
rf_model.fit(X_train, y_train)
y_pred_rf = rf_model.predict(X_test)

# ==========================================
# 5. EVALUATE AND COMPARE MODELS (R2, RMSE)
# ==========================================
def evaluate_model(name, y_true, y_pred):
    r2 = r2_score(y_true, y_pred)
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    mae = mean_absolute_error(y_true, y_pred)
    print(f"\n--- {name} ---")
    print(f"R2 Score : {r2:.4f}")
    print(f"RMSE     : {rmse:.4f}")
    print(f"MAE      : {mae:.4f}")
    return r2, rmse

lr_r2, lr_rmse = evaluate_model("Linear Regression", y_test, y_pred_lr)
rf_r2, rf_rmse = evaluate_model("Random Forest Regression", y_test, y_pred_rf)
