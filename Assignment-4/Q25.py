# Assignment 4 - Question 25
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

def string_length(text):
    count = 0
    for ch in text:
        count += 1
    return count

word = input("Enter a string: ")
print("Length =", string_length(word))
