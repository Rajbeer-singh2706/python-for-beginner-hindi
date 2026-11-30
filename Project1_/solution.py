# Day 09: Mini Project 1 - Bill Splitter and Grade Calculator
# Solution file. Try the starter file yourself first.

print("=== Mini Project 1 ===")
print("1. Bill splitter")
print("2. Grade calculator")
choice = input("Choose 1 or 2: ")

if choice == "1":
    # ----- Bill splitter -----
    print()
    print("--- Bill Splitter ---")
    bill = float(input("Bill amount: "))
    tip_percent = float(input("Tip percent: "))
    people = int(input("Number of people: "))

    if bill < 0 or tip_percent < 0 or people < 1:
        print("Error: bill and tip cannot be negative, and people must be at least 1.")
    else:
        tip_amount = bill * tip_percent / 100
        total = bill + tip_amount
        share = total / people

        print()
        print(f"Tip: {tip_amount:.2f}")
        print(f"Total: {total:.2f}")
        print(f"Each person pays: {share:.2f}")

elif choice == "2":
    # ----- Grade calculator -----
    print()
    print("--- Grade Calculator ---")
    name = input("Student name: ")
    maths = float(input("Marks in Maths (out of 100): "))
    science = float(input("Marks in Science (out of 100): "))
    english = float(input("Marks in English (out of 100): "))

    if maths < 0 or maths > 100 or science < 0 or science > 100 or english < 0 or english > 100:
        print("Error: each mark must be between 0 and 100.")
    else:
        total = maths + science + english
        percentage = total / 3

        if percentage >= 90:
            grade = "A"
        elif percentage >= 75:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        elif percentage >= 40:
            grade = "D"
        else:
            grade = "F"

        if percentage >= 40:
            result = "Pass"
        else:
            result = "Fail"

        print()
        print(f"Student: {name}")
        print(f"Total: {total:.2f} out of 300")
        print(f"Percentage: {percentage:.2f}")
        print(f"Grade: {grade}")
        print(f"Result: {result}")

else:
    print("Error: please run the program again and type 1 or 2.")
