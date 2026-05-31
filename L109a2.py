from sklearn import datasets
from sklearn.svm import SVC

iris = datasets.load_iris()

X = iris.data[:, :2]
y = iris.target

model = SVC(kernel='linear')
model.fit(X, y)

print("Support Vectors:")
print(model.support_vectors_)