# Assignment 4 - Question 21
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

def sum_digits(num):
    num = abs(num)
    total = 0
    while num > 0:
        total = total + num % 10
        num = num // 10
    return total

number = int(input("Enter a number: "))
print("Sum of digits =", sum_digits(number))
