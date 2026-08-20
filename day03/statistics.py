import numpy as np

scores = np.array([11, 21, 32, 12, 43, 98, 33, 23, 87, 45, 67, 89, 90, 100, 34, 56, 78, 12, 34, 56])

print(f"Mean={np.mean(scores)}")
print(f"Median={np.median(scores)}")
print(f"Standard Deviation={np.std(scores)}")
print(f"Minimum={np.min(scores)}")
print(f"Maximum={np.max(scores)}")