# Write a program to modify a global variable inside a function using the global keyword.
count = 10

def change_count():
    global count
    count = 25

print("Before:", count)
change_count()
print("After:", count)
