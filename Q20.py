# Write a function to reverse a given string.
def reverse_string(text):
    return text[::-1]

value = input("Enter a string: ")
print("Reversed string:", reverse_string(value))
