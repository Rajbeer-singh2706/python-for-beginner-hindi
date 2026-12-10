# Day 16: Number guessing game (solution)
import random

secret = random.randint(1, 100)
max_attempts = 7
guesses = []
won = False

print("Guess a number from 1 to 100.")

while len(guesses) < max_attempts:
    guess = int(input("Your guess: "))
    guesses.append(guess)

    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high")
    else:
        won = True
        break

if won:
    print(f"Correct! You used {len(guesses)} attempts.")
else:
    print(f"No attempts left. The number was {secret}.")

print(f"Your guesses: {guesses}")
