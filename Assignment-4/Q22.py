# Assignment 4 - Question 22
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

def largest(numbers):
    big = numbers[0]
    for num in numbers:
        if num > big:
            big = num
    return big

values = [12, 45, 23, 9, 30]
print("Largest =", largest(values))
