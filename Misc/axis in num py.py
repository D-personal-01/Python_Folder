
import numpy as np

arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print("Original Array:")
print(arr)

print("\nSum:")
print("Axis 0:", np.sum(arr, axis=0))
print("Axis 1:", np.sum(arr, axis=1))

print("\nMean:")
print("Axis 0:", np.mean(arr, axis=0))
print("Axis 1:", np.mean(arr, axis=1))

print("\nMaximum:")
print("Axis 0:", np.max(arr, axis=0))
print("Axis 1:", np.max(arr, axis=1))

print("\nMinimum:")
print("Axis 0:", np.min(arr, axis=0))
print("Axis 1:", np.min(arr, axis=1))

print("\nStandard Deviation:")
print("Axis 0:", np.std(arr, axis=0))
print("Axis 1:", np.std(arr, axis=1))

print("\nTotal Sum:", np.sum(arr))
print("Overall Mean:", np.mean(arr))
