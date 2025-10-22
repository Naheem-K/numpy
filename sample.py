import numpy as np

# → Extract elements from index 2 to 4.

arr = np.array([10, 20, 30, 40, 50, 60])

print(arr[2:5:])           

# → Slice out the subarray containing [[6, 7], [10, 11]]
arr1 = np.array([[1, 2, 3, 4],
                 [5, 6, 7, 8],
                 [9, 10, 11, 12]])

print(arr1[1,1:3:1], arr1[2,:3:1])

arr3 = np.array([[5, 10, 15],
                 [20, 25, 30],
                 [35, 40, 45]])

ab = arr3[:,1]
print(ab)


A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

result = A*B
print(result)

A1 = np.array([[2, 0], [1, 3]])
B1 = np.array([[1], [4]])

print(A1@B1)





