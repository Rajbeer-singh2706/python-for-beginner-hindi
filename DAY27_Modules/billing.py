"""Small tools for bills."""

TAX_PERCENT = 5


def add_tax(amount):
    return amount + amount * TAX_PERCENT / 100


def total(prices):
    return sum(prices)


if __name__ == "__main__":
    print("Testing billing:", add_tax(100))
