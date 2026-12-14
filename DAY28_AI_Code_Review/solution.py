def average(marks):
    if not marks:
        return 0
    return sum(marks) / len(marks)

def grade(score):
    if score >= 80:
        return "A"
    elif score >= 60:
        return "B"
    return "C"

for marks in [[80, 90], []]:
    score = average(marks)
    print(f"{score} -> {grade(score)}")
