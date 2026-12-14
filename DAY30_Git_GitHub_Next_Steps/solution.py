def journey(projects):
    for number, name in enumerate(projects, start=1):
        print(f"{number}. {name}")
    print("30 days complete")

journey(["Bill splitter", "Number game", "Contact book", "Library manager"])
