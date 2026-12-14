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

# ==========================================
# 1. LOAD & PRE-PROCESS THE DATASET
# ==========================================
df = pd.read_csv("diabetes.csv")
print("Dataset Shape:", df.shape)
print(df.head())

# Replace biologically impossible zero values with median of respective columns
zero_not_accepted = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']
for col in zero_not_accepted:
    df[col] = df[col].replace(0, np.nan)
    df[col] = df[col].fillna(df[col].median())

# Separate features (X) and target label (y)
X = df.drop('Outcome', axis=1)
y = df['Outcome']  # 0 = Non-Diabetic, 1 = Diabetic

# Split into 80% Training and 20% Testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Feature Scaling (Mandatory for distance-based KNN)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# ==========================================
# 2. IMPLEMENT K-NEAREST NEIGHBORS (KNN)
# ==========================================
# General KNN (uniform weights)
knn = KNeighborsClassifier(n_neighbors=5, metric='euclidean', weights='uniform')
knn.fit(X_train_scaled, y_train)
y_pred = knn.predict(X_test_scaled)

# ==========================================
# 3. COMPUTE EVALUATION METRICS
# ==========================================
cm = confusion_matrix(y_test, y_pred)
accuracy = accuracy_score(y_test, y_pred)
error_rate = 1 - accuracy
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)

print("\n================ KNN EVALUATION METRICS ================")
print("Confusion Matrix:\n", cm)
print(f"\nAccuracy   : {accuracy * 100:.2f}% ({accuracy:.4f})")
print(f"Error Rate : {error_rate * 100:.2f}% ({error_rate:.4f})")
print(f"Precision  : {precision * 100:.2f}% ({precision:.4f})")
print(f"Recall     : {recall * 100:.2f}% ({recall:.4f})")

print("\nDetailed Classification Report:\n")
print(classification_report(y_test, y_pred, target_names=['Non-Diabetic (0)', 'Diabetic (1)']))

# Plot Confusion Matrix Heatmap
plt.figure(figsize=(6, 4))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
            xticklabels=['Predicted Non-Diabetic (0)', 'Predicted Diabetic (1)'],
            yticklabels=['Actual Non-Diabetic (0)', 'Actual Diabetic (1)'])
plt.title("KNN Confusion Matrix (diabetes.csv)")
plt.tight_layout()
plt.show()
