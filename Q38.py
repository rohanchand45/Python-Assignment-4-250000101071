# Write a program to demonstrate the difference between local and global variables having the same name.
value = "Global value"

def show_value():
    value = "Local value"
    print("Inside function:", value)

show_value()
print("Outside function:", value)
