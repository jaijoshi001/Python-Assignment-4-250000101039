# Assignment 4 - Question 49
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

# Create a module for calculating student marks.
module_code = """def total_marks(marks):
    return sum(marks)

def average_marks(marks):
    return sum(marks) / len(marks)
"""
with open("marks_module.py", "w") as file:
    file.write(module_code)

import marks_module

marks = [85, 90, 88, 78, 92]
print("Total =", marks_module.total_marks(marks))
print("Average =", marks_module.average_marks(marks))
