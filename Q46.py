# Write a program to demonstrate importing a module using an alias.
import math as m

number = float(input("Enter a non-negative number: "))
if number >= 0:
    print("Square root:", m.sqrt(number))
    print("Value of pi:", m.pi)
else:
    print("Square root is not real for a negative number.")
