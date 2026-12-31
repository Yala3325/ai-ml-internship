

import numpy as np
a = np.array([1, 2, 3, 4, 5])
b = np.array([[1, 2, 3],
              [4, 5, 6]])
c = np.array([[[1, 2], [3, 4]],
              [[5, 6], [7, 8]]])
print("1D Array:")
print(a)
print("Shape:", a.shape)
print("\n2D Array:")
print(b)
print("Shape:", b.shape)
print("\n3D Array:")
print(c)
print("Shape:", c.shape)
arr = np.array([10, 20, 30])
print("\nBroadcasting:")
print(b + arr)
print("\nAddition:")
print(a + 5)
print("\nMultiplication:")
print(a * 2)
print("\nSquare of elements:")
print(a ** 2)
m1 = np.array([[1, 2],
               [3, 4]])
m2 = np.array([[5, 6],
               [7, 8]])
result = m1 @ m2
print("\nMatrix Multiplication:")
print(result)
data = np.loadtxt("data/sample_dataset.csv",
                  delimiter=",",
                  skiprows=1,
                  usecols=(0, 1, 2, 3))
print("\nDataset Shape:", data.shape)
print("\nFirst 5 Rows:")
print(data[:5])
mean = np.mean(data, axis=0)
std = np.std(data, axis=0)
print("\nMean:")
print(np.round(mean, 2))
print("\nStandard Deviation:")
print(np.round(std, 2))
petal_length = data[:, 2]
petal_width = data[:, 3]
corr = np.corrcoef(petal_length, petal_width)
print("\nCorrelation:")
print(round(corr[0, 1], 4))