import numpy as np

numbers = np.array([10, 20, 30, 40, 50])

print(numbers)
print(numbers.shape)
print(numbers.mean())
print(numbers.max())
print(numbers.min())

matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(matrix)
print(matrix.shape)
print(matrix[0])  #first row
print(matrix[:, 1]) # second column
