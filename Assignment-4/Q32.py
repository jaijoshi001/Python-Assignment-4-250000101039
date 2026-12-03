# Assignment 4 - Question 32
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

def add_numbers(*args):
    total = 0
    for num in args:
        total = total + num
    return total

print("Sum =", add_numbers(10, 20, 30, 40))
