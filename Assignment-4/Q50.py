# Assignment 4 - Question 50
import os
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

# Create a package with two modules and import functions from both.
os.makedirs("student_package", exist_ok=True)

with open("student_package/__init__.py", "w") as file:
    file.write("")

with open("student_package/addition.py", "w") as file:
    file.write("def add(a, b):\n    return a + b\n")

with open("student_package/multiplication.py", "w") as file:
    file.write("def multiply(a, b):\n    return a * b\n")

from student_package.addition import add
from student_package.multiplication import multiply

print("Addition =", add(10, 5))
print("Multiplication =", multiply(10, 5))
