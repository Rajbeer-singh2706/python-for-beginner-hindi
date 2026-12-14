import billing

def main():
    prices = [120, 80, 250]
    amount = billing.total(prices)
    print(f"Total: {amount}")
    print(f"Each pays: {billing.split(amount, 3)}")

if __name__ == "__main__":
    main()
