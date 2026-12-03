# Assignment 4 - Question 33
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

def largest(numbers):
    big = numbers[0]
    for num in numbers:
        if num > big:
            big = num
    return big

values = [5, 15, 8, 25, 10]
print("Largest =", largest(values))
