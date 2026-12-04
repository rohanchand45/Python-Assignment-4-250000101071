# Write a function to check whether a string is a palindrome.
def is_palindrome(text):
    cleaned = text.casefold().replace(" ", "")
    return cleaned == cleaned[::-1]

value = input("Enter a string: ")
print("Palindrome" if is_palindrome(value) else "Not palindrome")
