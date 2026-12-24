"""Day 30 solution: a course journal."""

FILE_NAME = "journal.txt"


def add_note(day, note):
    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write(f"Day {day}: {note}\n")


def read_notes():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return file.read().splitlines()
    except FileNotFoundError:
        return []


add_note(30, "I learned Git and GitHub")
for line in read_notes():
    print(line)
