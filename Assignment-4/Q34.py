# Assignment 4 - Question 34
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

def count_cases(text):
    upper = lower = 0
    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
    return upper, lower

word = input("Enter a string: ")
u, l = count_cases(word)
print("Uppercase =", u)
print("Lowercase =", l)
