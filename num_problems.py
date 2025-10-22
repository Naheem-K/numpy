# ⿡ reshape() – Change the shape of an array
import numpy as np
ar = np.arange(1,9).reshape(2,4)
print("reshaped:",ar)


# ⿢ flatten() – Convert multi-dimensional array into 1D
arr2D = np.array([[10, 20], [30, 40], [50, 60]])
ab = arr2D.flatten()
print("flatten:",ab)


# ⿣ ravel() – Similar to flatten(), returns a view (faster)
arr = np.array([[1, 2, 3], [4, 5, 6]])
ad = arr.ravel()
ad[0]=100
print("ravel:",ad)


# ⿤ transpose() / .T – Swap rows and columns
arr2 = np.array([[1, 2, 3], [4, 5, 6]])
ap = arr2.transpose()
print("transposed:",ap)


# ⿥ concatenate() – Join two or more arrays
a3 = np.array([10, 20, 30])
b3 = np.array([40, 50, 60])

c3 = np.concatenate((a3,b3))
print("concatinated:",c3)


# ⿦ vstack() and hstack() – Stack vertically or horizontally
a7 = np.array([1, 2, 3])
b7 = np.array([4, 5, 6])

v = np.vstack((a7,b7))
h = np.hstack((a7,b7))

print("vstack:\n",v)
print("hstack:",h)


# ⿧ split() – Split an array into multiple parts (1D)
arr = np.array([5, 10, 15, 20, 25, 30])
nk = np.split(arr,3)
print(nk)



# ⿩ unique() – Find unique elements in an array
ak = np.array([2, 4, 4, 2, 5, 5, 7, 7, 7])
ac = np.unique(ak)
print(ac)


# 🔟 Mixed Challenge
arr3 = np.array([[1, 2, 2], [3, 4, 4], [5, 6, 6]])

f = arr3.flatten()
print(f)
u = np.unique(f)
print(u)
r = f.reshape(2, -1)
print("Reshape", r)
t = r.transpose()
print('transposed',t)



