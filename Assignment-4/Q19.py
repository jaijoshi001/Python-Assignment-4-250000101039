# Assignment 4 - Question 19
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

def palindrome(text):
    return text == text[::-1]

word = input("Enter a string: ")
if palindrome(word):
    print("Palindrome")
else:
    print("Not palindrome")
