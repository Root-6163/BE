import time

# 1. Recursive Function
def fib_recursive(n):
    if n < 2:
        return 1
    return fib_recursive(n - 1) + fib_recursive(n - 2)

# 2. Non-Recursive (Iterative) Function
def fib_iterative(n):
    if n < 2:
        return 1
    prev = 1
    pprev = 1
    result = 0
    for i in range(1, n):
        result = prev + pprev
        pprev = prev
        prev = result
    return result

# Main Execution Block
if __name__ == "__main__":
    n = int(input("Enter an integer: "))

    # Measure Iterative Approach
    start_time = time.perf_counter()
    iter_val = fib_iterative(n)
    iter_time = time.perf_counter() - start_time
    print(f"Fib iter {n} = {iter_val} took {iter_time:.8f} seconds")

    # Measure Recursive Approach
    start_time = time.perf_counter()
    rec_val = fib_recursive(n)
    rec_time = time.perf_counter() - start_time
    print(f"Fib rec  {n} = {rec_val} took {rec_time:.8f} seconds")

