#print("DAY 7 - CONTROL FLOW - PART2- Main1.py")

pin_correct = True 
balance = 1000
print(f"Your balance : {balance}")

amount = int(input("Enter withdraw amout: "))


if pin_correct:
    if amount <= balance:
        print("Take Your cash ")
    else:
        print("Insuffiect Balance")
else:
    print("Wrong Pin")
