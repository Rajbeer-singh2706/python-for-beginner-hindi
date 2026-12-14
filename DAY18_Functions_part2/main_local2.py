
## tea_cost ke local variable kaun kaun se hai 
## variable : cups, cost 
def tea_cost(cups):
    cost = cups * 15
    return cost 

## snack_cost ke local variable kaun kaun se hai 
## variable : packets, cost
def snack_cost(packets):
    cost = packets * 10
    return cost  

print(tea_cost(5))
print(snack_cost(5))