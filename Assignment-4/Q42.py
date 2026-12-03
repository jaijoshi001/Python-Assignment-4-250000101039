# Assignment 4 - Question 42
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

# Create a simple module containing arithmetic functions.
module_code = """def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    return "Cannot divide by zero"
"""
with open("calculator_module.py", "w") as file:
    file.write(module_code)

import calculator_module

print("Addition:", calculator_module.add(10, 5))
print("Subtraction:", calculator_module.subtract(10, 5))
print("Multiplication:", calculator_module.multiply(10, 5))
print("Division:", calculator_module.divide(10, 5))
