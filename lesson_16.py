# -*- coding: utf-8 -*-
"""
Get Programming: Learn to Code With Python
Chapter 16: Repeating Tasks with Loops

Created on Mon Aug  9 17:00:23 2021
18 June 2026 - created functions for 3 original operations and added docstrings
             - general cleanup
             - added hello_loop()

@author: Nate
"""

def echo():
    '''print 'echo' 4 times'''
    for _ in range(4):
        print("echo")


def crazy():
    '''print crazy eight times'''
    for _ in range(8):
        print("crazy")


def centipede():
    '''print 'centipede' one hundred times'''
    for _ in range(100):
        print("centipede")


def hello_loop():
    '''Get a number from the user and print 'Hello' that many times'''
    # Continuing this book 5 years later, I can see I have learned!
    try:
        number_of_hellos = int(input("Enter a whole number: "))
        for _ in range(number_of_hellos):
            print("Hello")
    except ValueError:
        print("That is not a valid integer. Please try again.")
