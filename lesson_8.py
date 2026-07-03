# -*- coding: utf-8 -*-
"""
Get Programming: Learn to Code With Python
Chapter 8: Advanced String Operations

Created on Sat Apr 10 14:38:36 2021
19 June 2026 - created functions with docstrings for each operation
             - general cleanup

@author: Nate

find() and rfind() to find a specific substring within a string. as with 
changing case of strings previously, find and rfind require dot notation: 
a.rfind("E") would return 16. for more than one equal substring, only the 
index of the first one found will be returned. A -1 is returned if the 
substring does not exist in the string.

"""

def find_and_rfind():
    ''' Examples of using find() and rfind() '''
    who = "me myself and I"

    who.find("and") # returns 10. 10 is the starting index for "and" in who
    who.find("you") # returns -1, because the substring does not exist in who
    who.find("e")   # returns 1, because that is the first occurence of "e" in who
    who.rfind("el") # returns a 6, because the first occurence from the end of the
                    # string is at index 6


def more_examples():
    '''More examples of find() and rfind()'''
    a = "python 4 ever&EVER"

    print(a.find("E"))
    print(a.find("eve"))
    print(a.rfind("rev"))
    print(a.rfind("VER"))
    print(a.find(" "))
    print(a.rfind(" "))


def keyword_in():
    ''' Using keyword 'in':
      returns Boolean for a string containing a substring '''

    a = "python 4 ever&EVER"
    # Returns True:
    print("on" in a)

    # Returns True, because the empty string "" occurs in every string:
    print("" in a)

    # Returns False:
    print("2 * 2" in a)


def using_replace():
    '''Using replace()'''

    a = "Raining in the spring time."

    print(a.replace("R", "r"))

    print(a.replace("ing", ""))

    print(a.replace(".", "!"))

    b = a.replace("time", "tiempo")

    print(b)


def more_stuff():
    '''Practice the lessons learned '''
    ewpsr = "Eat Work Play Sleep repeat"

    # Take the substring "Work" from 'ewpsr', make it all lowercase, and add "ing"
    Work = ewpsr[4:8].lower() + "ing"
    # Do the same thing with the substring "Play"
    Play = ewpsr[9:13].lower() + "ing"

    # These two lines of code were incorperated into the previous lines
    # playing = Play.lower() + "ing"
    # working= Work.lower() + "ing"

    # Concatenate the two new strings into one string
    print(Work + " " + Play)

    print(final) # Not sure what this was doing, but here it is

    # Now do it all in one line of code:
    print(ewpsr[4:8].lower() + "ing " + ewpsr[9:13].lower() + "ing")
