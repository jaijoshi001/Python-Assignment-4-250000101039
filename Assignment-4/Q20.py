# Assignment 4 - Question 20
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

def reverse_string(text):
    result = ""
    for ch in text:
        result = ch + result
    return result

word = input("Enter a string: ")
print("Reverse =", reverse_string(word))
