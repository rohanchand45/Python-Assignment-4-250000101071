# Write a function to calculate the average of a list of numbers.
def average(numbers):
    return sum(numbers) / len(numbers) if numbers else 0

values = [10, 20, 30, 40, 50]
print("Average:", average(values))
