# Write a function that accepts three numbers and returns the greatest number.
def greatest(a, b, c):
    return max(a, b, c)

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
z = float(input("Enter third number: "))
print("Greatest number:", greatest(x, y, z))
