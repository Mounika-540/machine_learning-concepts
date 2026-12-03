import numpy as np

x = np.array([0, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6, 6.5])

y = (x - 3)**2

for i in range(len(x)):
    print("x =", x[i], "f(x) =", y[i])

min_value = np.min(y)
min_index = np.argmin(y)

print("Minimum value:", min_value)
print("Minimum x:", x[min_index])