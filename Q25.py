# Write a function to find the length of a string without using the len() function.
def string_length(text):
    count = 0
    for character in text:
        count += 1
    return count

value = input("Enter a string: ")
print("Length:", string_length(value))
