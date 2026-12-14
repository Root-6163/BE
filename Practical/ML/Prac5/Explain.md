### Step-by-Step Explanation of the K-Means Clustering Code

This program groups sales orders from `sales_data_sample.csv` into natural customer/order segments using **Unsupervised K-Means Clustering**, and finds the best number of clusters ($K$) mathematically using the **Elbow Method**.

---

### 1. Loading & Pre-processing the Dataset

```python
df = pd.read_csv("sales_data_sample.csv", encoding="latin1")
features = ['QUANTITYORDERED', 'PRICEEACH', 'SALES', 'MSRP']
X = df[features].dropna()

```

* **`encoding="latin1"`**: `sales_data_sample.csv` contains special European characters (such as accented customer/city names). Without `encoding="latin1"`, `pd.read_csv()` throws a `UnicodeDecodeError` in Python.
* **`features = ['QUANTITYORDERED', 'PRICEEACH', 'SALES', 'MSRP']`**: Selects continuous numeric columns that represent order size, unit price, total revenue, and manufacturer suggested retail price—removing text columns like `ORDERNUMBER`, `STATUS`, `CUSTOMERNAME`, and `COUNTRY` which cannot be averaged into centroids.
* **`X.dropna()`**: Removes any rows with missing values in those 4 columns.

```python
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

```

* **Why `StandardScaler` is mandatory for K-Means:**
* `SALES` ranges up to `14,082`, while `QUANTITYORDERED` ranges from `6` to `97`.
* Because K-Means assigns points using Euclidean distance, `SALES` alone would completely dominate clustering if unscaled. `StandardScaler` normalizes every column to **mean = 0** and **standard deviation = 1** so all 4 features carry equal weight.



---

### 2. Finding Optimal $K$ with the Elbow Method

```python
wcss = []  # Within-Cluster Sum of Squares (Inertia)
K_range = range(1, 11)

for k in K_range:
    kmeans = KMeans(n_clusters=k, init='k-means++', random_state=42, n_init=10)
    kmeans.fit(X_scaled)
    wcss.append(kmeans.inertia_)

```

* **`wcss` / `kmeans.inertia_**`: **Within-Cluster Sum of Squares (WCSS)** measures how tightly packed the data points are around their cluster centroids:

$$\text{WCSS} = \sum_{j=1}^{k} \sum_{x_i \in C_j} \Vert{}x_i - \mu_j\Vert{}^2$$

* Lower WCSS means tighter, more compact clusters.
* **`init='k-means++'`**: Smart centroid initialization that spreads initial centroids far apart from each other—preventing poor clustering caused by bad random starting points.
* **`n_init=10`**: Runs K-Means 10 times with different centroid seeds and keeps the run with the lowest WCSS.
* **The `for` loop (`k = 1` to `10`):**
* At $K = 1$, all points belong to one giant cluster, so WCSS is very high (`11,292`).
* As $K$ increases, WCSS drops rapidly until **$K = 3$** (`4,482`). Beyond $K = 3$, adding extra clusters only splits existing groups slightly, creating a visible **"elbow" bend** on the graph at $K = 3$.



---

### 3. Training the Final K-Means Model

```python
optimal_k = 3
kmeans_final = KMeans(n_clusters=optimal_k, init='k-means++', random_state=42, n_init=10)
df_clustered = X.copy()
df_clustered['Cluster'] = kmeans_final.fit_predict(X_scaled)

```

* **`fit_predict(X_scaled)`**: Runs K-Means until centroids stop moving (convergence) and assigns every row in the dataset a cluster ID (`0`, `1`, or `2`).
* **`df_clustered.groupby('Cluster').mean()`**: Computes the average `QUANTITYORDERED`, `PRICEEACH`, `SALES`, and `MSRP` for each cluster so you can interpret what each group represents in business terms (e.g., high-value bulk orders vs. low-price budget orders).

---

### 4. Visualizing the Clusters

```python
sns.scatterplot(
    data=df_clustered,
    x='SALES',
    y='PRICEEACH',
    hue='Cluster',
    palette='viridis',
    s=60
)

```

* Plots every sales order on a 2D scatter graph (`SALES` on the X-axis, `PRICEEACH` on the Y-axis) and colors each dot according to its assigned `Cluster` (`0`, `1`, or `2`), visually confirming three distinct order segments.
