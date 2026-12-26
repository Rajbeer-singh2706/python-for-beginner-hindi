def say_hello(name):
    return f"Hello, {name}"

print("__name__ in greet.py is:", __name__)

if __name__ == "__main__":
    print(say_hello("test user"))
