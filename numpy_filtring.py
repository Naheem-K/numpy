import numpy as np

lst = np.array([[50,60,40,89,90],[89,78,56,75,99]])

mark = lst[lst>50]
print(mark)

#filtering with logical operator

import numpy as np

new_mark = np.array([[50,60,40,89,90],[89,78,56,75,99]])
result = new_mark[(new_mark>50) & (new_mark<90)] #if the mark greater than 50 and less than 90
print(result)



new_mar = np.array([[50,60,40,89,90],[89,78,56,75,99]])
r = new_mar[(new_mar>50) | (new_mar<90)]
print(r)



new = np.array([[50,60,40,89,90],[89,78,56,75,99]])
rs = new[~(new>50)]      #Tilda(~)
print(rs) 

# 1. Basic Filtering + Sum
mk = np.array([45, 78, 23, 90, 67, 88, 34, 59])
nk = mk[mk>50]
print(np.sum(nk))


# 2. Filtering + Mean
arr = np.array([12, 45, 67, 89, 34, 22, 90, 100])
ar1 = arr[(arr>40)&(arr<90)]
print(np.mean(ar1))


# 3. Filtering + Max
num = np.array([[10,20,30,40],[50,55,60,65],[70,75,80,90]])
n = num[num>50]
print(np.max(n))


# 4. Filtering + Min
data = np.array([120, 56, 89, 45, 38, 99, 140, 110])
D = data[data<50]
print(np.min(D))


# 5. Filter Before Sum
array = np.array([[10, 20, 30],
                  [40, 50, 60],
                   [70, 80, 90]])
A = array[(array>30)&(array<80)]
print(np.sum(A))


# 6. Count Filtered Elements
scores = np.array([34, 56, 78, 90, 45, 66, 89, 91, 50])
s = scores[scores>60]
print("score above 60",s)
print(len(s))
print(np.mean(scores))



# 7. Chained Conditions + Aggregation
ns = np.random.randint(1,101,15)
print("Array:",ns)
nk = ns[(ns<20)|(ns>80)]
print("filtered number:",nk)
print(np.mean(nk))
print(np.sum(nk))
