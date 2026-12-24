"""billing.py: a small module with bill tools."""
TAX_RATE = 5


def add_tax(amount):
    return amount + amount * TAX_RATE / 100


def split_bill(amount, people):
    return round(amount / people, 2)


if __name__ == "__main__":
    print("Testing billing:", add_tax(100))
