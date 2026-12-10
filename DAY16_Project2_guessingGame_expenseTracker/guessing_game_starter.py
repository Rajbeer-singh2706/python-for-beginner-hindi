# Day 16: Number guessing game (starter)
import random

secret = random.randint(1, 100)
max_attempts = 7
guesses = []

# Step 1: print a welcome message
# Step 2: loop while len(guesses) < max_attempts
# Step 3: ask for a number and add it to guesses
# Step 4: print "Too low", "Too high" or "Correct" (use break)
# Step 5: after the loop, print all guesses
