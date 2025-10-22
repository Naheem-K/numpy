import numpy as np

ar = np.array([[1,2,3,4,5],[6,7,8,9,10]])
print(np.sum(ar))
print(np.mean(ar))
print(np.argmin(ar))
print(np.max(ar))
print(np.argmax(ar))
print(np.min(ar))


import numpy as np

ar1 = np.array([[1,2,3,4,5],[6,7,8,9,10]])
print("colom wise",np.sum(ar1,axis=1))
print("Row wise",np.sum(ar1,axis=0))


#product of all element
import numpy as np

ar2 = np.array([[1,2,3,4,5],[6,7,8,9,10]])
print("product of element",np.prod(ar2))

