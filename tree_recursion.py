def fibonacci(n):
    if n == 1 or n == 0:
        return n
    return fibonacci (n-1) + fibonacci (n-2)
    
print("The tree recursion (Fibonacci Sequence):")
for i in range(11):
    print(f"fib({i}) = {fibonacci(i)}")