# Assignment 4 - Question 17
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

def factorial(num):
    result = 1
    for i in range(1, num + 1):
        result = result * i
    return result

n = int(input("Enter a non-negative number: "))
if n >= 0:
    print("Factorial =", factorial(n))
else:
    print("Enter a non-negative number.")
