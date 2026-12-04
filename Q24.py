# Write a function to count vowels in a given string.
def count_vowels(text):
    return sum(1 for char in text.lower() if char in "aeiou")

value = input("Enter a string: ")
print("Number of vowels:", count_vowels(value))
