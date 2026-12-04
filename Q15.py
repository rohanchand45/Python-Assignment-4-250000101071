# Write a function to check whether a number is even or odd.
def check_even_odd(number):
    if number % 2 == 0:
        print("Even")
    else:
        print("Odd")

n = int(input("Enter an integer: "))
check_even_odd(n)
