import numpy as np

a = np.arange(1, 9).reshape((2,2,2))

print(a)

b = np.full(a.shape[:2], 1)

print(b.shape)

d = np.dstack((a, b))
print(d)

print(d.shape)