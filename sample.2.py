import numpy as np
# → Extract elements from index 1 to 6 with a step of 2.

arr = np.array([5, 10, 15, 20, 25, 30, 35, 40])
print(arr[1:6:2])

# → Slice out the subarray [[22, 23], [32, 33]].

arr1 = np.array([[11, 12, 13, 14],
                 [21, 22, 23, 24],
                 [31, 32, 33, 34],
                 [41, 42, 43, 44]])

print(arr1[1,1:3:],arr1[2,1:3:])



# → Extract the last column using slicing.

arr2 = np.arange(1, 26).reshape(5, 5)

ab = arr2[:,-1]
print(ab)


# → Slice out the first two rows and last two columns.

arr3 = np.array([[100, 200, 300],
                 [400, 500, 600],
                 [700, 800, 900]])

print(arr3[0::1,1::],arr3[1::,0::1])

# 5. Create a 1D array of numbers from 50 to 100 (inclusive).
# → Extract every 5th element using slicing.


ar = ([50,60,70,80,90,100])
result = ar[::5]
print(result)




# 6. Multiply the following two matrices:
A = np.array([[2, 4], [6, 8]])
B = np.array([[1, 3], [5, 7]])

c = A*B
print(c)


# 8. Given:
# A = np.array([[3, 1], [0, 2]])
# B = np.array([[4], [5]])
# → Perform matrix multiplication (A @ B) and explain the result.

A1 = np.array([[3, 1], [0, 2]])
B1 = np.array([[4], [5]])

result = A1@B1
print(result)

