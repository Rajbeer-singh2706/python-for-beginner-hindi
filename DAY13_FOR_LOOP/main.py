expenses = [250, 120, 400, 80, 520]

big_count = 0 
big_total = 0 

for expense in expenses:
    if expense > 300:
        big_count +=1 
        big_total+= expense

print(f"Large Expense : {big_count}")
print(f"Large Total : {big_total}")