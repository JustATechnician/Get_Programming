# -*- coding: utf-8 -*-
"""
Get Programming: Learn to Code With Python
Chapter 18: Repeating tasks with conditions

Created on Mon Jun 29 2026

@author: Nate
"""

def one_and_fourteen():
    '''Have the user try to guess your secret number'''
    secret_number = 15  # Could also make this a string to avoid errors with int()
    guess = int(input("Pick a number between 1 and 14: "))
    while guess != secret_number:
        guess = int(input("That is incorrect. Please guess again: "))
    print(f"You guessed that the number was {secret_number}!")
    print("I'm sorry for playing a trick on you.")


def while_loop():
    '''Convert this code into a 'for' loop'''
    password = "robot fort flower graph"
    space_count = 0
    i = 0
    while i < len(password):
        if password[i] == " ":
            space_count += 1
        i += 1
    print(space_count)


def for_loop():
    '''The previous 'while' loop as a 'for' loop'''
    password = "robot fort flower graph"
    space_count = 0
    for char in password:
        # print(char) - debug
        if char == " ":
            space_count += 1    # Originally had '=+' and that doesn't work
            # print(space_count) - debug
    print(space_count)


def twenty_one_tries():
    '''Give the user 21 tries to guess a word'''
    secret_word = "blowfish"
    tries = 1
    max_tries = 21
    print("I'll give you 21 chances to guess the word I'm thinking of.")
    guess = input("What is your guess: ")
    while guess != secret_word:
        if tries > max_tries:
            print("You have run out of tries. Please play again.")
            break
        guess = input("Wrong! Guess again: ")
        tries += 1
    if tries <= max_tries and guess == secret_word:
        print(f"You guessed correctly in just {tries} tries! Thank you, come again!")


def infinite_loop():
    '''Original function contains an infinite loop. The fix will be commented'''
    num = 8
    guess = int(input("Guess my number: "))
    while guess != num:
        guess = int(input("Nope! Guess again: "))   # This guess was not converted to int (used AI)
    print("That's it!")


def play_a_game():
    '''This function is supposed to continue to ask to play, but I didn't do that'''
    number = 7
    choice = input("Do you want to play a game?: ")
    if choice[0].lower() == "y":
        print("I am thinking of a number between 1 and 10.")
        guess = int(input("Guess the number: "))
        while guess != number:
            guess = int(input("That's not it. Try again: "))
        print("That's it!")
    print("Come back again soon!")
