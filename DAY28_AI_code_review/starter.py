def total_price(cart):
    total = 0
    for price, qty in cart:
        total = price * qty
    return total


def apply_discount(total):
    if total > 500:
        return total - total * 10
    return total


def top_student(marks):
    best = ""
    for name in marks:
        best = name
    return best


total = total_price([(200, 2), (100, 1)])
print("Total:", total)
print("To pay:", apply_discount(total))
print("Top:", top_student({"Asha": 91, "Ravi": 75}))
