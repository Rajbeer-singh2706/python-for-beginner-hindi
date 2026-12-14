# global variable
COUNT = 10

def change_count():
    global COUNT 
    COUNT = 99
    print(f"Inside : {COUNT}")

change_count()

print(f"OUTSIDE : {COUNT}")
