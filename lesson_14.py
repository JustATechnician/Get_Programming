# -*- coding: utf-8 -*-
"""
Get Programming: Learn to Code With Python
Chapter 14: Making More Complicated Decisions

Created on Mon May 24 19:49:45 2021
19 June 2026 - created functions with docstrings for each operation
             - general cleanup

@author: Nate
"""

def positive_or_negative():
    ''' Which is it, or is it 0? '''
    num = int(input("Enter a number: "))
    if num > 0:
        print("num is positive")
    elif num < 0:
        print("num is negative")
    else:
        print("num is zero")


def number_relations():
    '''Get two numbers from the user and compare them'''

    num_1 = int(input("Enter a number: "))
    num_2 = int(input("Enter another number: "))

    # Are they equal?
    if num_1 == num_2:
        print("These numbers are equal.")
    # Is the first greater?
    elif num_1 > num_2:
        print("The first number is larger than the second number.")
    # Is the second greater?
    elif num_1 < num_2:
        print("The second number is larger than the first number.")
    # Error handling?
    else:
        print("You did it wrong.")


def vowels_in_string():
    '''Get input from the user and determine if all vowels have been used'''

    sentence = input("Tell me something: ")

# I wonder if there is a way to find all vowels in one conditional. This one I
# tried did not work and I had to try for each one individually.
# if ("a" "e" "i" "o" "u") in sentence == True:

    if ("a" in sentence) and ("e" in sentence) and ("i" in sentence) and ("o" in sentence) and ("u" in sentence):
        print("You used every vowel!")

# I had to make some variables to see what was going on. My methods were not
# correct. I wanted to know the location of "z", to know how to get the index
# for the end of the string that was entered. who_z was the ticket!
    where_z = sentence.rfind("z")
    print(where_z)
    when_z = sentence[::]
    print(when_z)
    who_z = sentence[-1]
    print(who_z)

    if (sentence[0] == "a" or sentence[0] == "A") and sentence[-1] == "z":
        print("And that's sort of alphabetical...")
    else:
        print("That's very interesting!")
