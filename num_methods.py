import numpy as np

ap = np.arange(1,11)
s = np.arange(1,11).reshape(10,1)
c = ap*s
print(c)


# ⿡ reshape() – Change the shape of an array
arr = np.array([1, 2, 3, 4, 5, 6])
reshaped = arr.reshape(2, 3)
print("reshape():\n", reshaped)


# ⿢ flatten() – Convert multi-dimensional array into 1D
arr2D = np.array([[1, 2, 3], [4, 5, 6]])
flat = arr2D.flatten()
print("flatten():", flat)


# ⿣ ravel() – Similar to flatten(), returns a view (faster)
arr2D = np.array([[10, 20], [30, 40]])
ravelled = arr2D.ravel()
print("ravel():", ravelled)


# ⿤ transpose() / .T – Swap rows and columns
arr2D = np.array([[1, 2, 3], [4, 5, 6]])
trsns = arr2D.transpose()
print(trsns)


# ⿥ concatenate() – Join two or more arrays
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
j = np.concatenate((a,b),axis=0)
print("concatenated():",j)


# ⿦ vstack() and hstack() – Stack vertically or horizontally
a1 = np.array([1, 2, 3])
b1 = np.array([4, 5, 6])

v = np.vstack((a1,b1))
h = np.hstack((a1,b1))
print("vstack:\n",v)
print("hstack:",h)


# ⿧ split() – Split an array into multiple parts
arr = np.array([10, 20, 30, 40, 50, 60])
parts = np.split(arr, 3)
print("split():", parts)


# ⿨ unique() – Find unique elements in an array
arr = np.array([1, 2, 2, 3, 4, 4, 5])
unique_values = np.unique(arr)
print("unique():", unique_values)
