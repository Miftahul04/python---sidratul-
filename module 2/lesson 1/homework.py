number_items = int(input("How many items are you buying?"))
total = 0
for i in range(1, number_items + 1):
    price = float(input(f"Enter price for items {i}: $"))
    total += price
if total > 50:
    total = total * 0.9
final_amount = round(total, 2)
print(f"\nFinal amount due: ${final_amount:.2f}")