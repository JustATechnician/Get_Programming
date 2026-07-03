# -*- coding: utf-8 -*-
"""
Get Programming: Learn to Code With Python
Chapter 13: Introducing Decisions in your Programs

Created on Sat May  8 18:39:08 2021
19 June 2026 - created functions with docstrings for each operation
             - general cleanup

@author: Nate
"""

def example_decision():
    ''' Get a number from a user, compare it to 0, and print a statement'''
    num = int(input("Enter a number: "))
    if num > 0:
        print(num, "is positive")
    if num < 0:
        print(num, "is negative")
    print("finished comparing", num, "to 0")


def word_for_word():
    '''
    Get a word from the user and repeat it back
    include a message if there is a space
    '''
    the_word = input("Enter a word: ")

    print(the_word)
    if " " in the_word:
        print("You did not follow directions.")


def sum_of_numbers():
    '''
    Ask the user for two numbers
    Print the sum with a message if the sum is negative
    '''
    num_one = input("Enter a number: ")
    num_two = input("Enter another number: ")
    onetwo_sum = int(num_one) + int(num_two)
    print(onetwo_sum)
    if (onetwo_sum) < 0:
        print("Wow, a negative sum!")



# -----------------------------------------------------------------------------
#         Listing 13.4 Comparing series and nested conditionals:
# -----------------------------------------------------------------------------

def series_conditionals():
    ''' Program will test each conditional '''
    num_a = int(input("Number? "))
    num_b = int(input("Number? "))
    if num_a < 0:
        print(str(num_a), "is negative.")
    if num_b < 0:
        print(str(num_b), "is negative.")
    print("Finished!")

def nested_conditionals():
    ''' Program will only reach the second condition after passing first '''
    num_c = int(input("Number? "))
    num_d = int(input("Number? "))
    if num_c < 0:
        print(str(num_c), "is negative.")
        if num_d < 0:
            print(str(num_d), "is negative.")
    print("Finished")
