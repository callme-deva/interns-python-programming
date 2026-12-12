#Write a 'guess the number' game using a while loop and the random module that tells the player 'too high' or 'too low' and counts the tries.

import random

secret_number = random.randint(1, 100)
tries = 0
guess = 0

print("I am thinking of a number between 1 and 100.")

while guess != secret_number:
    guess = int(input("Enter your guess: "))
    tries += 1

    if guess > secret_number:
        print("Too high! Try again.")
    elif guess < secret_number:
        print("Too low! Try again.")
    else:
        print("Correct! You guessed it in", tries, "tries.")