# Write a Python program to create a user-defined module containing a function to calculate the square of a number and import it into another program.
from pathlib import Path
import importlib.util

module_code = """def square(number):
    return number ** 2
"""
Path("square_module.py").write_text(module_code, encoding="utf-8")

spec = importlib.util.spec_from_file_location("square_module", "square_module.py")
square_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(square_module)

number = float(input("Enter a number: "))
print("Square:", square_module.square(number))
