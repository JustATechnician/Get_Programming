# -*- coding: utf-8 -*-
"""
Get Programming: Learn to Code With Python
Chapter 21: Modularity and Abstraction with functions

Created on Fri Jul 3 2026

@author: Nate
"""
def set_color(name, color):
    '''Set a color to an object'''
    print(f"The {name} is {color}.")


def get_inversion(num):
    '''Please take a number...'''
    print("Please wait until your number is called.")
    print(f"Your current number is {num}.")
    print(f"We are currently serving number {num - 99}.")


def say_my_name():
    '''Bitch'''
    print("Michelle! Michelle.")


def age_of_tree():
    '''Return the age of a tree'''
    tree_age = 150
    return tree_age


def translate_dog(bark):
    '''What does the dog say'''
    return hex(bark)


def cloud_animal(img):
    '''What does this cloud look like?'''
    print("He looka like a man.")


def look_in_fifty(img):
    '''Age this image by fifty years'''
    return img + 50


def guess_card(number, suit, bet):
    '''Can you guess the card?'''
    money_won = 0
    guessed = False
    if number == 8 and suit == "hearts":
        money_won = 10 * bet
        guessed = True
    else:
        money_won = bet / 10

    return guessed, money_won

# print(guess_card(8, "hearts", 10))
# print(guess_card("8", "hearts", 10))
# guess_card(10, "spades", 5)
# (amount, did_win) = guess_card("eight", "hearts", 80)
# print(did_win)
# print(amount)

def make_sentence(who, what):
    '''who did what'''
    doing = who + " is " + what
    return doing

def show_story(person, action, number, thing):
    '''who did what to which'''
    what = make_sentence(person, action)
    num_times = str(number) + " " + thing
    my_story = what + " " + num_times
    print(my_story)


## LINES TO RUN FROM THE BOOK:
# who = "Hector"
# what = "eating"
# thing = "bananas"
# number = 8

# sentence = make_sentence(who, thing)
# print(make_sentence(who, what))
# your_story = show_story(who, what, number, thing)
# my_story = show_story(sentence, what, number, thing)
# print(your_story)

def calculate_total(price, percent):
    '''Not just the tip'''
    total = round(price + (price * percent/100), 2) # Had to round the entire equation, of course
    return total

def call_function():
    '''Calls the calculate_total function'''
    my_total = calculate_total(20, 15)
    print(f"I spent ${my_total} on dinner last night.")

def call_function_2():
    '''Calls the function with different values'''
    my_total = calculate_total(78.55, 20)
    print(f"You owe me ${my_total} for lunch.")

call_function()
call_function_2()
