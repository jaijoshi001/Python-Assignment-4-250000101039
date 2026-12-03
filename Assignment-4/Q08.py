# Assignment 4 - Question 08
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

import math

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
gcd = math.gcd(a, b)
if gcd != 0:
    lcm = abs(a * b) // gcd
else:
    lcm = 0
print("GCD =", gcd)
print("LCM =", lcm)
