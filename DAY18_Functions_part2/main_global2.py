# global variable
COUNT = 10

def change_count():
    # new local variable
    COUNT = 99
    print(f"Inside : {COUNT}")

change_count()

print(f"OUTSIDE : {COUNT}")

## Inside : 99
## OUTSIDE : 10
