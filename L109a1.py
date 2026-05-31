from sklearn.datasets import load_iris

iris = load_iris()

print("Dataset Name: Iris")
print("Features:")
print(iris.feature_names)

print("\nTarget Classes:")
print(iris.target_names)

print("\nFirst Sample:")
print(iris.data[0])