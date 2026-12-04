# Write a program to demonstrate how local variables behave when two different functions use variables with the same name.
def first_function():
    message = "Variable in first function"
    print(message)

def second_function():
    message = "Variable in second function"
    print(message)

first_function()
second_function()
