# Write a function to find the greatest among three numbers.
def greatest(a, b, c):
    return max(a, b, c)

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
z = float(input("Enter third number: "))
print("Greatest:", greatest(x, y, z))
