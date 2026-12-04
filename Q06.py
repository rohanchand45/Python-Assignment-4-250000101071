# Write a program to calculate the square root of a number using the math module.
import math
number = float(input("Enter a number: "))
if number >= 0:
    print("Square root:", math.sqrt(number))
else:
    print("Square root is not real for a negative number.")
