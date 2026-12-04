price = 250
quantity = 4 

subtotal = price * quantity
discount = subtotal * 10 / 100
final_bill = subtotal - discount

print(f"Final bill : {final_bill}")

# uv run python debug_demo.py