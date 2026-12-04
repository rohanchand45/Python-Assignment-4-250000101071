# Write a function to calculate the factorial of a number.
def factorial(number):
    result = 1
    for value in range(1, number + 1):
        result *= value
    return result

n = int(input("Enter a non-negative integer: "))
if n >= 0:
    print("Factorial:", factorial(n))
else:
    print("Factorial is not defined for negative numbers.")
