import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# ==========================================
# 1. LOAD & PRE-PROCESS THE DATASET
# ==========================================
# Note: sales_data_sample.csv uses 'latin1' encoding
df = pd.read_csv("sales_data_sample.csv", encoding="latin1")
print("Dataset Shape:", df.shape)
print(df.head())

# Select relevant numeric features for clustering
features = ['QUANTITYORDERED', 'PRICEEACH', 'SALES', 'MSRP']
X = df[features].dropna()

print("\nSelected Features Summary:\n", X.describe())

# Feature Scaling (Mandatory for distance-based K-Means)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# ==========================================
# 2. ELBOW METHOD TO FIND OPTIMAL K
# ==========================================
wcss = []  # Within-Cluster Sum of Squares (Inertia)
K_range = range(1, 11)

for k in K_range:
    kmeans = KMeans(n_clusters=k, init='k-means++', random_state=42, n_init=10)
    kmeans.fit(X_scaled)
    wcss.append(kmeans.inertia_)

# Print WCSS values for each K
print("\nWCSS (Inertia) for K = 1 to 10:")
for k, inertia in zip(K_range, wcss):
    print(f"K = {k:2d} -> WCSS = {inertia:.2f}")

# Plot the Elbow Curve
plt.figure(figsize=(8, 4))
plt.plot(K_range, wcss, marker='o', linestyle='--', color='blue')
plt.title("Elbow Method for Optimal K (sales_data_sample.csv)")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("WCSS (Inertia)")
plt.xticks(K_range)
plt.grid(True)
plt.show()

# ==========================================
# 3. APPLY K-MEANS CLUSTERING (OPTIMAL K = 3)
# ==========================================
optimal_k = 3  # Determined from the 'elbow' bend in the plot
kmeans_final = KMeans(n_clusters=optimal_k, init='k-means++', random_state=42, n_init=10)
df_clustered = X.copy()
df_clustered['Cluster'] = kmeans_final.fit_predict(X_scaled)

print("\nCluster Counts:\n", df_clustered['Cluster'].value_counts())
print("\nCluster Mean Profiles:\n", df_clustered.groupby('Cluster').mean())

# ==========================================
# 4. VISUALIZE THE CLUSTERS
# ==========================================
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df_clustered,
    x='SALES',
    y='PRICEEACH',
    hue='Cluster',
    palette='viridis',
    s=60
)
plt.title(f"K-Means Clusters (K = {optimal_k}) — Sales vs. Price Each")
plt.xlabel("Total Sales")
plt.ylabel("Price Each")
plt.legend(title="Cluster")
plt.grid(True)
plt.show()
