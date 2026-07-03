# -*- coding: utf-8 -*-
"""
Created on Wed May  5 21:40:22 2021
Conversion to functioin started Nov 14, 2022

@author: Nate Becker
"""

"""
------------------------------------------------------------------------------
Lesson 12: Capstone Project: Name Mashup
------------------------------------------------------------------------------
Write a program that automagically combines two names given by the user:
    Tell the user to give two names in the format FIRST LAST
    Show the user two possible new names in the format FIRST LAST
    The new first name is a combination of the two first names given by the 
    user, and the new last name is a combination of the last names given by
    the user. For example: Alice Cat and Bob Dog could be Bolice Dot
"""
# Get a celebrity's name from the user
name1 = input("Please give me a celebrity's name: ")
# Seperate the first and last names by finding the space between them
name1space = name1.find(" ")
fname1 = name1[:name1space]
lname1 = name1[name1space + 1:]

# Get another celebrity's name
name2 = input("Please give me another celebrity's name: ")
# Seperate the names again
name2space = name2.find(" ")
fname2 = name2[:name2space]
lname2 = name2[name2space +  1:]

# Seperate the first names into two parts
fname1a = fname1[:int(len(fname1)/2)]
fname1b = fname1[int(len(fname1)/2):]

fname2a = fname2[:int(len(fname2)/2)]
fname2b = fname2[int(len(fname2)/2):]

# Seperating the last names into two parts
lname1a = lname1[:int(len(lname1)/2)]
lname1b = lname1[int(len(lname1)/2):]

lname2a = lname2[:int(len(lname2)/2)]
lname2b = lname2[int(len(lname2)/2):]

# Combine the parts of the first and last names and display them
print(fname1a + fname2b, lname1a + lname2b, "or", fname2a + fname1b, lname2a + lname1b)
"""
print(fname2a + fname1b, lname2a + lname1b)
"""
