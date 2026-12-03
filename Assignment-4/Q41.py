# Assignment 4 - Question 41
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

# This program creates a module file and imports its function.
module_code = "def square(num):\n    return num * num\n"

with open("square_module.py", "w") as file:
    file.write(module_code)

import square_module

number = int(input("Enter a number: "))
print("Square =", square_module.square(number))
