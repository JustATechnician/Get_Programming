# -*- coding: utf-8 -*-
"""
Get Programming: Learn to Code With Python
Chapter 15: Capstone Project - Choose Your Own Adventure

Created on Tue Jun  8 09:14:33 2021
19 June 2026 - created functions with docstrings for each operation
             - general cleanup

@author: Nate

Use conditionals and branching to create a story. At each scene, the user will
enter a word. The word will tell the program which path to continue following.
Your program should handle all possible paths that the user might choose, but
doesn't need to handle any unexpected input from the user.
"""

def game_intro():
    '''Introduction to the game and rules'''
    print("You have found yourself lost in the woods.")
    print("You need to find your way back to civilization.")
    print("Available commands will appear in CAPITAL letters.")
    print("'GIVE UP' and any unrecognized commands will exit the game")
    print(" ")
    print("First things first, have a LOOK around.")


def the_game():
    '''Beginning the game'''
    do = input(":: ")
    if do == "LOOK":
        print("You look around you and see a trail a short distance away.")
        print("The trail goes off to the LEFT and the RIGHT. Which way will you go?")
        do = input(":: ")
        if do == "LEFT":
            print("You head up the trail and before long you come accross deep gorge.")
            print("It looks like there used to be a bridge, but it's useless now.")
            print("You can either try to CLIMB down and back up the other side, or find a way " \
            "AROUND it")
            do = input(":: ")
            if do == "CLIMB":
                print("You start climbing, but you do not have proper gear.")
                print("You make it about half way down before you slip and fall to your death.")
                print("GAME OVER")
            elif do == "AROUND":
                print("You try to follow the gorge and make your way around.")
                print("After a while it starts getting dark. You miss a step and fall to your death.")
                print("GAME OVER")
        elif do == "RIGHT":
            print("You travel along the trail and after a short while you find a creek")
            print("You can either stop for a DRINK or FOLLOW the creek to try to find a town")
