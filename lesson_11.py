# -*- coding: utf-8 -*-
"""
Get Programming: Learn to Code With Python
Chapter 11: Interacting with the User - Practice using print() and input()

Created on Sun Apr 25 20:37:50 2021
19 June 2026 - created functions with docstrings for each operation
             - general cleanup

@author: Nate
"""

def mixed_statements():
    ''' See what happens when running these statements '''
    def statement_one():
        print(13 - 1)

    def statement_two():
        "nice"

    def statement_three():
        a = "nice"
        b = " is the new cool"
        print(a.capitalize() + b)

    def statement_four():
        a = 1
        b = 2
        c = a / b
        print(a,"/",b,"=",c)

    def statement_five():
        add = str(a)+"/"+str(b)+"="+str(c)
        print(add)

    def statement_six():
        sweet = "cookies"
        savory = "pickels"
        num = 100

        print(num,savory,"and",num,sweet)
        print("I choose the "+sweet.upper()+"!")

    def statement_seven():
        ''' These don't do anything '''
        input("Tell me a secret.")

        input("What is your favorite color?")

        input("Enter one of the following: #, $, %, or *")

        input("Where do you live? ")
        print("I live in Boston.")

        # This does something because it assigns input to a variable
        user_place = input("Where do you live? ")
        text = user_place.capitalize()

        print(text + "?")

        print("I hear it's nice in "+ text + "!")

    def statement_eight():
        fav_song = input("What is your favorite song? ")
        print(fav_song)
        print(fav_song)
        print(fav_song)


def celeb_names():
    '''Take input from the user, a celebrity's first and last name'''
    celeb_name = input("Enter the name of your favorite celebrity: ")

    # Setup variables for each name and one to find the index of the space
    space_place = celeb_name.find(" ")
    celeb_first = celeb_name[:space_place]
    celeb_last = celeb_name[(space_place + 1):]


    # Print the first and last names on seperate lines
    print(celeb_first)
    print(celeb_last)


# I wondered what would happen when you only enter one name. Say, Madonna. 
# The program returned:
#     Madonn
#     Madonna

# If only one name was entered, the celeb_first variable would 
# be missing the last letter. The variable space_place in this case equaled -1 
# because there is no space in the user-entered string. Even though I have not
# gotten to this point in the book, I am familiar with if-else statements. It 
# took a few tries to get the syntax, but the result is as follows:


# Look for a -1 for the index of a space, because this means there isn't one
    if space_place == -1:
# This will print the variable for the LAST name becuase the -1 for space
# indexes all but the last letter of the user-entered first name.
        print(celeb_last)
# If there is a space in the user-entered string, it will print normally
    else:
        print(celeb_first)
        print(celeb_last)


def square_a_number():
    '''Does what it says'''
    user_input = input("Enter a number to find the square of: ")

    # root_num = int(user_input)
    root_num = float(user_input)

    print(root_num * root_num)


def multiply_numbers():
    '''Does what it says'''
    num1 = float(input("Enter a number: "))
    num2 = float(input("Enter another number: "))
    print(num1, "*", num2, "=", num1*num2)


def b_tothepowerof_e():
    '''
    This program asks the user for two numbers, stored in the variables b and e
     and then calculates and prints the power b^e with an appropriate message
    '''
    import time

    b = input("Enter a number: ")
    time.sleep(1)
    print("Thank you.")
    time.sleep(1)
    e = input("Enter another number: ")
    time.sleep(1)
    print("Thank you.")
    time.sleep(1)
    result = int(b)**int(e)
    print(" ")
    print(b, "to the power of", e, "=", result)


def conversation():
    '''
    This program asks for the user's name and age and stores them in 
    appropriate variables, greets the user and calculates the user's age in 25 
    years
    '''
    import time

    player1 = input("What is your name? ")
    print("That's a stu... I mean, that's a lovely name.")
    time.sleep(1)
    age = int(input("How old are you, " + player1 + "? ")) + 25
    time.sleep(.5)
    print("Damn", player1 + ", in 25 years you will be", age)


# END OF LESSON 11!
