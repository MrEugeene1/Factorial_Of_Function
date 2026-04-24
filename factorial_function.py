def factorial_function(n):
    if n < 0:
        return None
    if n < 2:
        return 1

    product = 1
    for i in range(2, n + 1):
        product *= i
    return product


n = int(input("Enter a number: "))
result = factorial_function(n)
if result is not None:
    print(f"The factorial of {n} is {result}.")
else:
    print("Factorial is not defined for negative numbers.")

for n in range(1, 6):  # testing
    result = factorial_function(n)
    print(n, result)

