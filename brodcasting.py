#numpy brodcasting used to mathematical operation

#A = np.array([1,2,3,4]) - shape (1,4)
#B = 5 - ([5,5,5,5]) - Brodcasting
#c = A+B                    (1,4)

#C = [6,7,8,9]


import numpy as np

ar1 = np.array([1,2,3,4])
ar2 = 5
ar3 = ar1+ar2
print(ar3)


import numpy as np
AB = np.array([[1],[2],[3]])
AC = np.array([10,20,30])
C = AB+AC
print(C)




x = np.array([[1,2,3],[4,5,6]])

y = np.array([[10,],[20]])

z = x+y
print(z)

# 1. Add a scalar
a = np.array([1,2,3])
b = np.array([2,3,8])

c = a+b
print(C)

import numpy as np
arr6 = np.array([5,10,15])
arr9 = 3
total = arr6+arr9
print(total)

# 2. Add a row vector to a matrix
A1 = np.array([[1, 2, 3],
              [4, 5, 6]])
b1 = np.array([10, 20, 30])

c1 = A1+b1
print(c1)

# 3. Add a column vector to a matrix
A = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])
c2 = np.array([[100],
              [200],
              [300]])

d1 = A+c2
print(d1)
# 4. Multiply a matrix by a row vector
import numpy as np
A2 = np.array([[2, 4, 6],                           #0 D(dimension) - scaler ,
                                                    #1 D array vector
              [1, 3, 5]])                           #2 D array matrix
b2 = np.array([1, 2, 3])                            #3 D ,4 D Tensor

c3 = A2*b2
print(c3)

# 5. Multiply a matrix by a column vector
A5 = np.array([[2, 4],
              [6, 8],
              [10, 12]])
c5 = np.array([[1],
              [2],
              [3]])

d2 = A5*c5
print(d2)

# 6. Mix row and column vector

a3 = np.array([[1],
              [2],
              [3]])
b3 = np.array([10, 20, 30])

c6 = a3+b3
print(c6)


# 7. Subtract two arrays

av= np.array([[1, 2, 3]])
bv = np.array([[10],
              [20],
              [30]])

cv = av-bv
print(cv)

# 8. Scale each column differently

Ap = np.array([[1, 2, 3],
              [4, 5, 6]])
scale = np.array([2, 3, 4])

sc = Ap*scale
print(sc)

nk = np.array([1,2,3])
ns = np.array([2,3])

cd = nk+ns
print(cd)

