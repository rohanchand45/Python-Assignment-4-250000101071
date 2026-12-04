# Write a program to calculate the value of sine, cosine and tangent for a given angle.
import math
angle = float(input("Enter angle in degrees: "))
radians = math.radians(angle)
print("Sine:", math.sin(radians))
print("Cosine:", math.cos(radians))
if math.isclose(math.cos(radians), 0, abs_tol=1e-12):
    print("Tangent is undefined for this angle.")
else:
    print("Tangent:", math.tan(radians))
