def total_price(cart):
    total = 0
    for price, qty in cart:
        total += price * qty
    return total


def apply_discount(total):
    if total >= 500:
        return total - total * 10 / 100
    return total


def top_student(marks):
    if not marks:
        return None
    return max(marks, key=marks.get)


total = total_price([(200, 2), (100, 1)])
assert total == 500
print("Total:", total)
print("To pay:", apply_discount(total))
print("Top:", top_student({"Asha": 91, "Ravi": 75}))
