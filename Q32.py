# Write a function to demonstrate variable-length arguments using *args.
def add_numbers(*args):
    print("Sum:", sum(args))

add_numbers(10, 20)
add_numbers(10, 20, 30, 40)
