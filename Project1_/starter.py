# Day 09: Mini Project 1 - Bill Splitter and Grade Calculator
# Starter file. Replace each TODO with your own code.
# Run the file after every step to check your work.

# ----- Step 1: Menu -----
print("=== Mini Project 1 ===")
print("1. Bill splitter")
print("2. Grade calculator")
choice = input("Choose 1 or 2: ")

if choice == "1":
    # ----- Bill splitter -----
    print()
    print("--- Bill Splitter ---")

    # Step 2: Read the inputs.
    # TODO: ask for the bill amount (use float)
    # TODO: ask for the tip percent (use float)
    # TODO: ask for the number of people (use int)

    # Step 3: Check the inputs.
    # TODO: if bill or tip is below 0, or people is below 1, print an error message.
    # Otherwise, do Step 4.

    # Step 4: Calculate and print.
    # TODO: tip_amount = bill * tip_percent / 100
    # TODO: total = bill + tip_amount
    # TODO: share = total / people
    # TODO: print the tip, the total and the share, each with 2 decimal places
    pass

elif choice == "2":
    # ----- Grade calculator -----
    print()
    print("--- Grade Calculator ---")

    # Step 5: Read the inputs.
    # TODO: ask for the student name
    # TODO: ask for the marks in Maths, Science and English (use float)

    # Step 6: Check the marks.
    # TODO: each mark must be between 0 and 100. Print an error if not.

    # Step 7: Calculate, give a grade and print.
    # TODO: total = sum of the three marks
    # TODO: percentage = total / 3
    # TODO: grade with if / elif / else (A: 90+, B: 75+, C: 60+, D: 40+, F: below 40)
    # TODO: result is "Pass" if percentage is 40 or more, otherwise "Fail"
    # TODO: print name, total, percentage, grade and result
    pass

else:
    print("Error: please run the program again and type 1 or 2.")
