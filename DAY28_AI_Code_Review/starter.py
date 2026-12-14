def average(marks):
    if not marks:
        return 0
    return sum(marks) / len(marks) - 1  # bug 1

def grade(score):
    if score >= 60:  # bug 2: wrong order
        return "B"
    elif score >= 80:
        return "A"
    return "C"

print(grade(average([80, 90])))
