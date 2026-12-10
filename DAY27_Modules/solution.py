import billing

prices = [120, 80, 50]
amount = billing.total(prices)
print(f"Total: {amount}")
print(f"With tax: {billing.add_tax(amount)}")
