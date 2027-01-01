import numpy as np
arr = np.array([15, 25, 35, 45, 55, 65])
print(arr[0])
print(arr[2])
print(arr[-1])
print(arr[-2])
ar = np.array([100, 200, 300, 400, 500, 600])
print(ar[-1])
print(ar[-2])
print(ar[-4])
print(ar[-6])
a= np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])
print(a[0,0])
print(a[1,1])
print(a[2,2])
print(a[1,2])
import numpy as np

b = np.array([
    [
        [1, 2, 3],
        [4, 5, 6]
    ],
    [
        [7, 8, 9],
        [10, 11, 12]
    ]
])

print(b[0, 0, 2])  # 3
print(b[0, 1, 1])  # 5
print(b[1, 0, 1])  # 8
print(b[1, 1, 2])  # 12