import time
import random
import matplotlib.pyplot as plt
import math


# 1. O(1) – Constant Time
def constant_time(arr):
    total = 0
    for _ in range(1000000):
        total += 1
    return total


# 2. O(n) – Linear Time
def linear_time(arr):
    total = 0
    for x in arr:
        for _ in range(1000):
            total += x
    return total


# 3. O(n^2) – Quadratic Time
def quadratic_time(arr):
    total = 0
    for i in arr:
        for j in arr:
            total += i * j
    return total


# 4. O(log n) – Logarithmic Time
def logarithmic_time(n):
    count = 0
    while n > 1:
        for _ in range(100000):
            count += 1
        n //= 2
    return count


sizes = [100, 1000, 5000, 10000]

constant_times = []
linear_times = []
quadratic_times = []
log_times = []

for n in sizes:

    arr = list(range(n))

    # Constant
    start = time.time()
    constant_time(arr)
    constant_times.append(time.time() - start)

    # Linear
    start = time.time()
    linear_time(arr)
    linear_times.append(time.time() - start)

    # Quadratic
    start = time.time()
    quadratic_time(arr)
    quadratic_times.append(time.time() - start)

    # Logarithmic
    start = time.time()
    logarithmic_time(n)
    log_times.append(time.time() - start)


# Plot
plt.figure(figsize=(8,6))

plt.plot(sizes, constant_times, marker='o', label="O(1)")
plt.plot(sizes, linear_times, marker='o', label="O(n)")
plt.plot(sizes, quadratic_times, marker='o', label="O(n^2)")
plt.plot(sizes, log_times, marker='o', label="O(log n)")

plt.yscale("log")

plt.xlabel("Input Size (n)")
plt.ylabel("Execution Time (log scale)")
plt.title("Growth Rate Comparison (Log Scale)")
plt.legend()
plt.grid(True, which="both")

plt.show()