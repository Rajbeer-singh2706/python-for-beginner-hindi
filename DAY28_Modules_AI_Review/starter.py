"""Day 28 starter. Keep billing.py in the same folder. Run: uv run starter.py"""

# Exercise 1. Import math. Print the square root of 81.


# Exercise 2. Import only ceil from math. Print ceil(7.2).


# Exercise 3. Import math with the short name m. Print m.floor(9.8).


# Exercise 4. Import date from datetime. Print the year of date(2026, 12, 25).


# Exercise 5. Import random. Call random.seed(1), pick a number from 1 to 6 and print whether it is between 1 and 6.


# Exercise 6. Import your billing module. Print the total for 200 with tax.


# Exercise 7. Import split_bill from billing. Split 900 among 4 people.


# Exercise 8. Print TAX_RATE from billing.


# Exercise 9. Add tax to each amount in [100, 300] with billing. Print each result.


# Exercise 10. (harder) Catch the error when split_bill(500, 0) is called. Print People must be more than 0.


# Mini challenge: Review and fix
# 1. Run the code below. It gives a wrong average. It gives no error message.
# 2. Ask a free AI tool to review it. Say what the code should do.
# 3. Check each suggestion. Keep only what you understand.
# 4. Fix the code. An empty list must give 0.
# 5. Run it with [60, 70, 80, 90] and with [].

def average(marks):
    total = 0
    for m in marks:
        total = total + m
    return total / 3

print(average([60, 70, 80, 90]))
