# Write a program to create a module containing functions for addition, subtraction, multiplication and division.
from pathlib import Path
import importlib.util

module_code = """def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b
"""
Path("calculator_module.py").write_text(module_code, encoding="utf-8")

spec = importlib.util.spec_from_file_location("calculator_module", "calculator_module.py")
calculator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(calculator)

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
print("Addition:", calculator.add(x, y))
print("Subtraction:", calculator.subtract(x, y))
print("Multiplication:", calculator.multiply(x, y))
if y != 0:
    print("Division:", calculator.divide(x, y))
else:
    print("Division: Cannot divide by zero")
