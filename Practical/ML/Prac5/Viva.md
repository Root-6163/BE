### Viva Questions & Answers: K-Means Clustering (ML Assignment 6)

#### **1. What is Clustering, and why is it called Unsupervised Learning?**

* **Clustering** is the task of grouping similar data points together into homogeneous clusters such that points within the same cluster are as similar as possible, while points in different clusters are as dissimilar as possible.
* It is **Unsupervised Learning** because the dataset has **no target labels ($y$)**—the algorithm discovers hidden patterns and natural groupings purely from the input features ($X$).

#### **2. Explain the step-by-step working of the K-Means algorithm.**

1. **Choose $K$:** Specify the number of clusters $K$.
2. **Initialize Centroids:** Randomly select $K$ initial cluster centers (or use `k-means++`).
3. **Assignment Step:** Calculate the Euclidean distance from every data point to each centroid, and assign each point to its **nearest centroid**.
4. **Update Step:** Recalculate each centroid as the **arithmetic mean** of all points assigned to that cluster.
5. **Repeat:** Repeat steps 3 and 4 iteratively until centroids stop moving (convergence) or the maximum number of iterations is reached.

#### **3. What is WCSS (Inertia), and how does the Elbow Method work?**

* **WCSS (Within-Cluster Sum of Squares):** Measures the sum of squared Euclidean distances between every data point and its assigned cluster centroid ($\text{WCSS} = \sum_{j=1}^{k} \sum_{x_i \in C_j} \Vert{}x_i - \mu_j\Vert{}^2$).
* **Elbow Method:** As $K$ increases from $1$ to $10$, WCSS decreases monotonically (reaching $0$ when $K = N$). We plot WCSS vs. $K$ and pick the **"elbow" point**—where the rate of decrease sharply slows down—because adding more clusters beyond that point gives minimal improvement while increasing model complexity.

#### **4. What is `k-means++` initialization, and what problem does it solve?**

* **Problem with random initialization:** Standard K-Means can converge to a **poor local minimum** (bad clusters) if two random initial centroids happen to land right next to each other.
* **`k-means++` solution:** Picks the first centroid randomly, and then selects each subsequent centroid with probability proportional to its **squared distance from the nearest existing centroid**—spreading initial centroids far apart for faster and more reliable convergence.

#### **5. Why did we use `encoding="latin1"` when reading `sales_data_sample.csv`?**

`sales_data_sample.csv` contains ISO-8859-1 (`latin1`) encoded characters (such as accented European city/contact names) rather than standard UTF-8. Specifying `encoding="latin1"` prevents Python's `UnicodeDecodeError` when loading the CSV.

#### **6. How do K-Means, K-Medoids, and K-Medians differ?**

| Feature | K-Means | K-Medoids (PAM) | K-Medians |
| --- | --- | --- | --- |
| **Cluster Center** | **Mean** (virtual point) | **Actual data point** (medoid) | **Median** along each axis |
| **Distance Metric** | Euclidean ($L_2$) | Any metric (Manhattan, Cosine, etc.) | Manhattan ($L_1$) |
| **Outlier Sensitivity** | **High** (mean gets pulled by outliers) | **Low** (robust to outliers) | **Low** (median resists outliers) |

#### **7. What is the Silhouette Score, and how does it complement the Elbow Method?**

* When the Elbow curve is smooth and lacks a sharp bend, the **Silhouette Score** provides an exact quantitative check.
* For each point, it compares intra-cluster cohesion ($a$, average distance to points in the same cluster) against nearest-cluster separation ($b$, average distance to the nearest neighboring cluster):

$$S = \frac{b - a}{\max(a, b)}$$

* Values range from **$-1$ to $+1$** (closer to **$+1$** means well-separated, dense clusters).

#### **8. What are the main limitations of K-Means Clustering?**

1. **Requires $K$ in advance:** You must specify the number of clusters beforehand.
2. **Sensitive to outliers:** Extreme values pull the cluster mean away from the true center.
3. **Assumes spherical, equal-sized clusters:** Struggles with elongated, crescent-shaped, or varying-density clusters (where **DBSCAN** or **Hierarchical Clustering** works better).
4. **Sensitive to feature scale:** Unscaled features with large ranges dominate Euclidean distance.

#### **9. How is K-Means Clustering different from Hierarchical Clustering?**

* **K-Means:** Partitional clustering that requires specifying $K$ upfront, works fast ($O(n \cdot k \cdot i \cdot d)$) on large datasets, and produces flat clusters.
* **Hierarchical Clustering:** Builds a tree-like hierarchy (**Dendrogram**) either bottom-up (**Agglomerative**) or top-down (**Divisive**) without needing $K$ upfront, but is computationally expensive ($O(n^2)$ or $O(n^3)$) on large datasets.

#### **10. What is the Time Complexity of K-Means?**

$$O(N \times K \times I \times d)$$

Where **$N$** = number of data points, **$K$** = number of clusters, **$I$** = number of iterations until convergence, and **$d$** = number of features.
