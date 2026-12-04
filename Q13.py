# Write a function to calculate the area of a circle.
import math

def circle_area(radius):
    return math.pi * radius * radius

r = float(input("Enter radius: "))
print("Area:", circle_area(r))
