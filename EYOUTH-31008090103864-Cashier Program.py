# -*- coding: utf-8 -*-

# Future Mall Cashier Program

products = ["Rice", "Oil", "Meat", "Cheese", "Chicken"]

prices = [150, 250, 450, 180, 350]

total = 0
cart = []

print("===== Future Mall =====")

while True:
    print("\nProducts:")
    for i in range(len(products)):
        print(i + 1, "-", products[i], "-", prices[i], "EGP")

    choice = int(input("Enter product number (1-5): "))
    quantity = int(input("Enter quantity: "))

    subtotal = prices[choice - 1] * quantity
    total += subtotal

    cart.append([products[choice - 1], quantity, subtotal])

    again = input("Do you want to add another product? (yes/no): ")

    if again.lower() != "yes":
        break

discount = 0

if total > 500:
    discount = total * 0.10

final_total = total - discount

print("\n========== RECEIPT ==========")
print("Future Mall")
print("-----------------------------")


print("=" * 35)
print("         FUTURE MALL")
print("=" * 35)

for item in cart:
    print(f"{item[0]:<12} x{item[1]:<3} {item[2]} EGP")

print("-" * 35)
print(f"Subtotal : {total} EGP")
print(f"Discount : {discount} EGP")
print(f"Total    : {final_total} EGP")
print("=" * 35)
print("Thank you for shopping!")