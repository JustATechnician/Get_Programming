# -*- coding: utf-8 -*-
"""
Get Programming: Learn to Code With Python
Chapter 17: Customizing Loops

Created on Sat Jun 20 2026 - first two functions
29 June 2026 - Added the next three functions

@author: Nate
"""

def in_range():
    '''Print each number in the range'''
    for i in range(4,1,2):
        print(i)


def every_vowel():
    '''Print the word vowel for each vowel in a string'''
    user_string = input("Tell me something intersting: ")
    for char in user_string:
        if char.lower() in 'aeiou':
            print("vowel")


def print_sixes():
    '''Iterate over even numbers from 1 to 100, and count those that are divisible by 6'''
    sixes = 0
    for i in range(0,100,2):
        if i % 6 == 0:
            sixes += 1
    print(f"There are {sixes} even numbers between 1 and 100 that are divisible by 6.")


def number_of_somethings():
    '''There are 'n' books on a shelf...'''
    number = int(input("Enter a number between 1 and 99: "))
    for i in range(number):
        print(f"{number} books about python on the shelf, {number} books about Python")
        print(f"Take one down, pass it around, {number - 1} books about python on the wall.")
        number -= 1


def greet_names():
    '''Display a greeting to each name entered by a user'''
    # This lesson intended looping through all characters to find spaces, but, no.
    user_names = input("Enter the names of those you would like to greet, seperated by spaces: ")
    greeting_names = user_names.split() # Built in 'split' function accomplishes seperation
    for name in greeting_names:
        print(f"Hello, {name}!")
