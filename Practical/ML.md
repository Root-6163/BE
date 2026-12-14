data.drop()
data.shape()
data.describe()
info()
mat.plot()
plt.show()

# missing values
df.null().sum()

#Separete features and target 
df.drop("output",axis=1)
df["Outcome"]

#split dataset
X_train , X_test , Y_train , Y_test = train_test_split( X, Y, test_size=0.20 , random_state=42,stratify = y)
X_train.shape
X_test.shape


#Scalling 
scaler = StandardScaler()
Scaled_data = scaler.fit_transform(data)


confusion Matrix 
accuracy_score
precision
recall
error_rate
KNN
Kmean
clustering
elbow method


