"""Day 28 solutions. Keep billing.py in the same folder. Run: uv run solution.py"""

# Exercise 1
print("--- Exercise 1")
import math
print(math.sqrt(81))

# Exercise 2
print("--- Exercise 2")
from math import ceil
print(ceil(7.2))

# Exercise 3
print("--- Exercise 3")
import math as m
print(m.floor(9.8))

# Exercise 4
print("--- Exercise 4")
from datetime import date
print(date(2026, 12, 25).year)

# Exercise 5
print("--- Exercise 5")
import random
random.seed(1)
roll = random.randint(1, 6)
print(1 <= roll <= 6)

# Exercise 6
print("--- Exercise 6")
import billing
print(billing.add_tax(200))

# Exercise 7
print("--- Exercise 7")
from billing import split_bill
print(split_bill(900, 4))

# Exercise 8
print("--- Exercise 8")
import billing
print(billing.TAX_RATE)

# Exercise 9
print("--- Exercise 9")
import billing
for amount in [100, 300]:
    print(billing.add_tax(amount))

# Exercise 10
print("--- Exercise 10")
from billing import split_bill
try:
    split_bill(500, 0)
except ZeroDivisionError:
    print("People must be more than 0")

# Mini challenge
print("--- Mini challenge")


def average(marks):
    if not marks:
        return 0
    return sum(marks) / len(marks)


print(average([60, 70, 80, 90]))
print(average([]))
