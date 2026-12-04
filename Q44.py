# Write a program to demonstrate importing a specific function from a module.
from math import sqrt

number = float(input("Enter a non-negative number: "))
if number >= 0:
    print("Square root:", sqrt(number))
else:
    print("Square root is not real for a negative number.")
