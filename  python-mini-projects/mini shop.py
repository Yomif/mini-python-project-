# Mini Shopping System

print("Welcome to Brass Store")

item = input("Enter item name: ")
price = int(input("Enter item price: "))
quantity = int(input("Enter quantity: "))

total = price * quantity

print("\n--- Receipt ---")
print("Item:", item)
print("Price:", price)
print("Quantity:", quantity)
print("Total Cost:", total)

if total > 10000:
    discount = total * 0.1
    final_amount = total - discount
    print("Discount applied:", discount)
    print("Final Amount:", final_amount)
else:
    print("No discount applied.")