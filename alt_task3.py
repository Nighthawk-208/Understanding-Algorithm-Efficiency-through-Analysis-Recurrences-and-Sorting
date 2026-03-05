import time
import matplotlib.pyplot as plt


# Factorial
fact_calls = 0

def factorial(n):
    global fact_calls
    fact_calls += 1

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# Fibonacci Naive
fib_calls = 0

def fibonacci_naive(n):

    global fib_calls
    fib_calls += 1

    if n <= 1:
        return n

    return fibonacci_naive(n-1) + fibonacci_naive(n-2)


# Fibonacci Dynamic Programming
fib_dp_calls = 0

def fibonacci_dp(n, memo={}):

    global fib_dp_calls
    fib_dp_calls += 1

    if n in memo:
        return memo[n]

    if n <= 1:
        return n

    memo[n] = fibonacci_dp(n-1, memo) + fibonacci_dp(n-2, memo)

    return memo[n]


sizes = [5, 10, 15, 20]


fact_times = []
fib_naive_times = []
fib_dp_times = []

fact_call_counts = []
fib_naive_call_counts = []
fib_dp_call_counts = []


print("\n n | Fact Time | Fact Calls | Fib Naive Time | Fib Calls | Fib DP Time | Fib DP Calls")


for n in sizes:

    # Factorial
    fact_calls = 0

    start = time.time()

    for _ in range(500):
        factorial(n)

    fact_time = (time.time() - start) / 500

    fact_times.append(fact_time)
    fact_call_counts.append(fact_calls)


    # Fibonacci Naive
    fib_calls = 0

    start = time.time()

    fibonacci_naive(n)

    fib_time = time.time() - start

    fib_naive_times.append(fib_time)
    fib_naive_call_counts.append(fib_calls)


    # Fibonacci DP
    fib_dp_calls = 0

    start = time.time()

    fibonacci_dp(n, {})

    fib_dp_time = time.time() - start

    fib_dp_times.append(fib_dp_time)
    fib_dp_call_counts.append(fib_dp_calls)


    print(n, fact_time, fact_calls, fib_time, fib_calls, fib_dp_time, fib_dp_calls)


# Execution Time Graph
plt.figure(figsize=(8,6))

plt.plot(sizes, fact_times, marker='o', label="Factorial")
plt.plot(sizes, fib_naive_times, marker='o', label="Fibonacci Naive")
plt.plot(sizes, fib_dp_times, marker='o', label="Fibonacci DP")

plt.title("Execution Time Comparison (Task 3)")
plt.xlabel("Input Size (n)")
plt.ylabel("Execution Time (seconds)")
plt.legend()
plt.grid(True)

plt.show()


# Function Call Graph
plt.figure(figsize=(8,6))

plt.plot(sizes, fact_call_counts, marker='o', label="Factorial Calls")
plt.plot(sizes, fib_naive_call_counts, marker='o', label="Fibonacci Naive Calls")
plt.plot(sizes, fib_dp_call_counts, marker='o', label="Fibonacci DP Calls")

plt.title("Function Call Comparison (Task 3)")
plt.xlabel("Input Size (n)")
plt.ylabel("Number of Calls")
plt.legend()
plt.grid(True)

plt.show()