import time
import matplotlib.pyplot as plt


# Recurrence 1
# T(n) = T(n/2) + n

calls1 = 0

def recurrence1(n):

    global calls1

    calls1 += 1

    if n <= 1:
        return 1

    return recurrence1(n//2) + n


# Recurrence 2
# T(n) = 2T(n/2) + n

calls2 = 0

def recurrence2(n):

    global calls2

    calls2 += 1

    if n <= 1:
        return 1

    return recurrence2(n//2) + recurrence2(n//2) + n


sizes = [10, 50, 100, 200]

time_r1 = []
time_r2 = []

calls_r1 = []
calls_r2 = []


print("\n n | Rec1 Time | Rec1 Calls | Rec2 Time | Rec2 Calls")


for n in sizes:

    # Recurrence 1
    calls1 = 0

    start = time.time()

    for _ in range(200):
        recurrence1(n)

    r1_time = (time.time() - start) / 200

    time_r1.append(r1_time)
    calls_r1.append(calls1)


    # Recurrence 2
    calls2 = 0

    start = time.time()

    for _ in range(200):
        recurrence2(n)

    r2_time = (time.time() - start) / 200

    time_r2.append(r2_time)
    calls_r2.append(calls2)


    print(n, r1_time, calls1, r2_time, calls2)


# Execution Time Graph
plt.figure(figsize=(8,6))

plt.plot(sizes, time_r1, marker='o', label="T(n) = T(n/2) + n")
plt.plot(sizes, time_r2, marker='o', label="T(n) = 2T(n/2) + n")

plt.yscale("log")

plt.title("Execution Time of Recurrence Relations (Task 4)")
plt.xlabel("Input Size (n)")
plt.ylabel("Execution Time (seconds)")
plt.legend()

plt.grid(True, which="both")

plt.show()


# Recursive Calls Graph
plt.figure(figsize=(8,6))

plt.plot(sizes, calls_r1, marker='o', label="Calls for T(n)=T(n/2)+n")
plt.plot(sizes, calls_r2, marker='o', label="Calls for T(n)=2T(n/2)+n")

plt.title("Recursive Call Comparison (Task 4)")
plt.xlabel("Input Size (n)")
plt.ylabel("Number of Calls")
plt.legend()

plt.grid(True)

plt.show()