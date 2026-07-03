# -*- coding: utf-8 -*-
"""
Get Programming: Learn to Code With Python
Chapter 7: Introducing String Objects - sequences of characters

Created on Fri Apr  9 20:44:13 2021
19 June 2026 - created functions with docstrings for each operation
             - general cleanup

@author: Nate
"""
# -----------------------------------------------------------------------------
# Dot notation is used when a command was created to apply only to a certain
# object type:
#         -the string object name is first, instead of in parentheses:
#             for object "a", 'a.lower()' instead of 'lower(a)' will return the
#             string with all lowercase letters.
# -----------------------------------------------------------------------------

def guten_morgan():
    ''' Write one or more commands that uses the string "Guten Morgen" to get 'TEN' '''

    greeting = "Guten Morgen"

    # This method changes the string in the object 'greeting' to be all uppercase
    greeting = greeting.upper()

    print(greeting[2:5])


def racetrack():
    ''' Write one or more commands that uses the string "RaceTrack" to get 'Ace''''
    tarmac = "RaceTrack"

    # initiate an object with the desired characters from the origin string
    ace = tarmac[1:4]

    # Use the .capitalize() notation to capitalize the first letter of the
    # desired string and display the result
    print(ace.capitalize())
