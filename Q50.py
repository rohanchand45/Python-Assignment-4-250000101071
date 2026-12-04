# Write a program to create a simple user-defined package containing two modules and import functions from both modules.
from pathlib import Path
import importlib

package = Path("my_package")
package.mkdir(exist_ok=True)
(package / "__init__.py").write_text("", encoding="utf-8")
(package / "addition.py").write_text(
    "def add(a, b):\n    return a + b\n", encoding="utf-8"
)
(package / "multiplication.py").write_text(
    "def multiply(a, b):\n    return a * b\n", encoding="utf-8"
)

addition = importlib.import_module("my_package.addition")
multiplication = importlib.import_module("my_package.multiplication")

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
print("Sum:", addition.add(x, y))
print("Product:", multiplication.multiply(x, y))
