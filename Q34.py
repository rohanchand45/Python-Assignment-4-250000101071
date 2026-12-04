# Write a function that accepts a string and returns the number of uppercase and lowercase characters.
def count_case(text):
    uppercase = sum(1 for char in text if char.isupper())
    lowercase = sum(1 for char in text if char.islower())
    return uppercase, lowercase

value = input("Enter a string: ")
upper, lower = count_case(value)
print("Uppercase characters:", upper)
print("Lowercase characters:", lower)
