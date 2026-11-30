
print("================================")
print("   WELCOME TO MY PIZZA SHOP 🍕")
print("================================")

# Pizza prices
small = 5
medium = 10
large = 20

total_bill = 0

# Customer details
name = input("Enter your name: ")
address = input("Enter delivery address: ")

print("\nHello", name)

# Pizza ordering
while True:

    print("\n------ PIZZA MENU ------")
    print("1. Small Pizza  - Rs. 5")
    print("2. Medium Pizza - Rs. 10")
    print("3. Large Pizza  - Rs. 20")

    size = input("Choose pizza size (small/medium/large): ").lower()

    if size == "small":
        price = small
    elif size == "medium":
        price = medium
    elif size == "large":
        price = large
    else:
        print("Invalid size! Please try again.")
        continue

    print("\n------ PIZZA VARIETY ------")
    print("1. Cheese")
    print("2. Corn")
    print("3. Paneer")
    print("4. Cheese + Corn + Paneer")

    variety = input("Choose variety (1/2/3/4): ")

    if variety == "1":
        pizza = "Cheese"
    elif variety == "2":
        pizza = "Corn"
    elif variety == "3":
        pizza = "Paneer"
    elif variety == "4":
        pizza = "Cheese + Corn + Paneer"
    else:
        print("Invalid variety! Please try again.")
        continue

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Quantity must be greater than zero.")
        continue

    # Calculate price
    amount = price * quantity
    total_bill = total_bill + amount

    print("\nPizza:", pizza)
    print("Size:", size)
    print("Quantity:", quantity)
    print("Amount: Rs.", amount)

    # Ask for another pizza
    again = input("\nDo you want another pizza? (yes/no): ").lower()

    if again == "no":
        break

# Final bill
print("\n================================")
print("          FINAL BILL")
print("================================")
print("Customer Name:", name)
print("Delivery Address:", address)
print("Total Amount: Rs.", total_bill)
print("================================")
print("Thank you for ordering!")
print("Your pizza will be delivered soon! 🍕")
