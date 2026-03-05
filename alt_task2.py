import time
import random
import matplotlib.pyplot as plt


# Linear Search
def linear_search(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i
    return -1


# Binary Search
def binary_search(arr, key):

    low, high = 0, len(arr) - 1

    while low <= high:

        mid = (low + high) // 2

        if arr[mid] == key:
            return mid

        elif arr[mid] < key:
            low = mid + 1

        else:
            high = mid - 1

    return -1


# Measuring Best, Average, Worst Case
def measure_time(func, *args, repeat=2000):

    start = time.time()

    for _ in range(repeat):
        func(*args)

    end = time.time()

    return (end - start) / repeat


sizes = [1000, 3000, 5000, 10000]


linear_best = []
linear_avg = []
linear_worst = []

binary_best = []
binary_avg = []
binary_worst = []


for n in sizes:

    arr = sorted(random.sample(range(n * 10), n))

    # Linear Search
    linear_best.append(measure_time(linear_search, arr, arr[0]))
    linear_avg.append(measure_time(linear_search, arr, arr[n // 2]))
    linear_worst.append(measure_time(linear_search, arr, -1))

    # Binary Search
    binary_best.append(measure_time(binary_search, arr, arr[n // 2]))
    binary_avg.append(measure_time(binary_search, arr, arr[random.randint(0, n - 1)]))
    binary_worst.append(measure_time(binary_search, arr, -1))


# Plot Linear Search
plt.figure(figsize=(8,6))

plt.plot(sizes, linear_best, marker='o', label="Best")
plt.plot(sizes, linear_avg, marker='o', label="Average")
plt.plot(sizes, linear_worst, marker='o', label="Worst")

plt.yscale("log")

plt.title("Linear Search Cases (Log Scale)")
plt.xlabel("Input Size (n)")
plt.ylabel("Time (seconds)")
plt.legend()

plt.grid(True, which="both")

plt.show()


# Plot Binary Search
plt.figure(figsize=(8,6))

plt.plot(sizes, binary_best, marker='o', label="Best")
plt.plot(sizes, binary_avg, marker='o', label="Average")
plt.plot(sizes, binary_worst, marker='o', label="Worst")

plt.yscale("log")

plt.title("Binary Search Cases (Log Scale)")
plt.xlabel("Input Size (n)")
plt.ylabel("Time (seconds)")
plt.legend()

plt.grid(True)

plt.show()