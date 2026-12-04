# Write a program to use the math module to calculate the value of a mathematical expression.
import math

x = float(input("Enter a value for x (x must be non-negative): "))
if x >= 0:
    result = math.sqrt(x) + math.pow(x, 2) + math.sin(math.radians(x))
    print("Result:", result)
else:
    print("Please enter a non-negative value.")
