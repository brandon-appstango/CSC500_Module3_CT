food_charge = float(input("Enter the charge for your food: $"))

tip = food_charge * 0.18
tax = food_charge * 0.07
total = food_charge + tip + tax

print("\n--- Bill Summary ---")
print(f"Food Charge: ${food_charge:.2f}")
print(f"Tip (18%):   ${tip:.2f}")
print(f"Tax (7%):    ${tax:.2f}")
print(f"Total:       ${total:.2f}")

