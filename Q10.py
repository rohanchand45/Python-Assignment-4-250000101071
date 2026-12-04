# Write a program to demonstrate the use of ceil(), floor() and sqrt() functions.
import math
number = float(input("Enter a non-negative number: "))
print("Ceiling:", math.ceil(number))
print("Floor:", math.floor(number))
if number >= 0:
    print("Square root:", math.sqrt(number))
else:
    print("Square root is not real for a negative number.")
