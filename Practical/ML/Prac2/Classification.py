import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# ==========================================
# 1. LOAD & PRE-PROCESS THE DATASET
# ==========================================
df = pd.read_csv("emails.csv")
print("Dataset Shape:", df.shape)
print(df.head())

# Check for missing values
print("\nMissing Values:", df.isnull().sum().sum())
df = df.dropna()

# Drop 'Email No.' identifier column (non-numeric, not useful for prediction)
X = df.drop(['Email No.', 'Prediction'], axis=1, errors='ignore')
y = df['Prediction']  # 0 = Not Spam (Normal), 1 = Spam (Abnormal)

print("\nClass Distribution:\n", y.value_counts())

# Split into 80% Training and 20% Testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Feature Scaling (Crucial for distance-based KNN and margin-based SVM)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# ==========================================
# 2. K-NEAREST NEIGHBORS (KNN) CLASSIFIER
# ==========================================
knn_model = KNeighborsClassifier(n_neighbors=5, metric='euclidean')
knn_model.fit(X_train_scaled, y_train)
y_pred_knn = knn_model.predict(X_test_scaled)

# ==========================================
# 3. SUPPORT VECTOR MACHINE (SVM) CLASSIFIER
# ==========================================
svm_model = SVC(kernel='rbf', C=1.0, random_state=42)
svm_model.fit(X_train_scaled, y_train)
y_pred_svm = svm_model.predict(X_test_scaled)

# ==========================================
# 4. EVALUATE AND COMPARE PERFORMANCE
# ==========================================
def evaluate_classifier(name, y_true, y_pred):
    acc = accuracy_score(y_true, y_pred)
    cm = confusion_matrix(y_true, y_pred)
    print(f"\n================ {name} ================")
    print(f"Accuracy Score : {acc * 100:.2f}%")
    print("\nConfusion Matrix:\n", cm)
    print("\nClassification Report:\n", classification_report(y_true, y_pred, target_names=['Not Spam (0)', 'Spam (1)']))
    return acc, cm

knn_acc, knn_cm = evaluate_classifier("K-Nearest Neighbors (KNN)", y_test, y_pred_knn)
svm_acc, svm_cm = evaluate_classifier("Support Vector Machine (SVM)", y_test, y_pred_svm)

# Plot Confusion Matrices Side by Side
fig, axes = plt.subplots(1, 2, figsize=(12, 4))

sns.heatmap(knn_cm, annot=True, fmt='d', cmap='Blues', ax=axes[0],
            xticklabels=['Not Spam', 'Spam'], yticklabels=['Not Spam', 'Spam'])
axes[0].set_title(f"KNN Confusion Matrix (Acc: {knn_acc*100:.2f}%)")
axes[0].set_xlabel("Predicted")
axes[0].set_ylabel("Actual")

sns.heatmap(svm_cm, annot=True, fmt='d', cmap='Greens', ax=axes[1],
            xticklabels=['Not Spam', 'Spam'], yticklabels=['Not Spam', 'Spam'])
axes[1].set_title(f"SVM Confusion Matrix (Acc: {svm_acc*100:.2f}%)")
axes[1].set_xlabel("Predicted")
axes[1].set_ylabel("Actual")

plt.tight_layout()
plt.show()

