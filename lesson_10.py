# -*- coding: utf-8 -*-
"""
Get Programming: Learn to Code With Python
Chapter 10: Tuple Objects - Sequences of any kind of object

Created on Thu Apr 15 05:41:20 2021
19 June 2026 - created functions with docstrings for each operation
             - general cleanup

@author: Nate
"""

def tupid_stuple():
    '''Do some tuple things'''
    # Initialize a string
    word = "echo"
    # An empty tuple
    t = ()
    # And an integer
    count = 3

    # Write some code to make 
    # t = ("echo", "echo", "echo", "cho", "cho", "cho", "o", "o", "o")

    t = (count * word) + (count * word[1:]) + (count * word[3])
    print(t)
    # This returned "echoechoechochochochoooo"

    t = count * ('echo',)
    print(t)
    # Returns ('echo', 'echo', 'echo'). Getting closer

    t = (count * (word,)) + (count * (word[1:])) + (count * (word[3]))
    print(t)
    # Only tuples can be added to tuples, but it can be a tuple with a single 
    # object. I forgot to include commas after the objects so I was 
    # trying to add strings to tuples, which isn't allowed.

    # Final Solution:
    t = (count * (word,)) + (count * (word[1:],)) + (count * (word[3],))
    print(t)
    # Multiplication of string objects within tuples and adding the tuples
    # together. Indexing was used to alter the strings. This method changes the 
    # value of t, whereas print(t + (count * (word,)) etc. will leave t as an
    # empty tuple

def switch_variables():
    '''Switch the values of variables using tuples'''
    s = "strong"
    w = "weak"

    # This makes s = "weak" and w = "strong"
    (s, w) = (w, s)
    print(s)
    print(w)

    yes = "affirmative"
    no = "negative"

    (yes, no) = (no, yes)
    print(yes)
    print(no)
