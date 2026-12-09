
name = "IUT MARKET"
print(f"Welcome to {name}!")
print("Do you have account?")
user = input()
kirit = "Yes"
kirit2 = "No"
if user == kirit:
    print("You can continue your order!")
else:
    print("Please, create account!")
    register = int(input("Enter your number:+998"))
    while len(str(register)) != 9:
        print("Number must be exactly 9 digits. Try again!")
        register = int(input("Enter your number:+998"))
    register2 = input("Enter your name:")
    belgi = "=" * 30
    print(f"{belgi}\nAccount created\nNumber:+998{register}\nName:{register2}\nContinue your order\n{belgi}")
    print("You can continue your order!")
categories = ["Tobacco", "Fruits", "Beverages", "Vegetables", "Snacks",
              "Alcohol", "Groceries", "Stationery", "Hygiene products"]

products = {
    "Tobacco": {"Chapman": 30000, "Kent": 25000, "chapmanorg": 40000},
    "Fruits": {"Apple": 15000, "Banana": 20000, "Orange": 18000},
    "Beverages": {"Water": 4000, "Cola": 10000, "Juice": 12000},
    "Vegetables": {"Tomato": 12000, "Potato": 7000, "Onion": 5000},
    "Snacks": {"Chips": 12000, "Nuts": 40000, "Chocolate": 15000},
    "Alcohol": {"Beer": 15000, "Wine": 80000, "Vodka": 70000},
    "Groceries": {"Rice": 18000, "Sugar": 12000, "Oil": 25000},
    "Stationery": {"Pen": 3000, "Notebook": 8000, "Pencil": 2000},
    "Hygiene products": {"Soap": 15000, "Shampoo": 30000, "Toothpaste": 15000},
}
cart = []
total = 0
paid = False
while not paid:
    print("\n=====Categories=====")
    for i in range(len(categories)):
        print(i + 1, categories[i])
    print("0 Exit")

    choice = int(input("Choose a category number: "))
    if choice == 0:
        break

    category = categories[choice - 1]
    names = list(products[category])

    print("\n=====Products=====")
    for i in range(len(names)):
        print(i + 1, names[i], "-", products[category][names[i]], "sum")

    number = int(input("Choose a product number: "))
    product_name = names[number - 1]
    price = products[category][product_name]

    cart.append([product_name, price])
    total = total + price
    print(product_name, "added to your order.")

    print("\nYou can proceed to payment!")
    print("1 Continue shopping")
    print("2 Proceed to payment")
    print("3 Cancel this product")
    print("4 Remove a product from my order")
    step = input("Choose: ")
    if step == "3":
        cart.pop()
        total = total - price
        print(product_name, "cancelled.")

        if len(cart) == 0:
            print("Your order is empty. Back to categories.")
        else:
            print("\n1 Go to categories")
            print("2 Go to payment")
            after = input("Choose: ")
            if after == "2":
                step = "2"
    if step == "4":
        if len(cart) == 0:
            print("Your order is empty.")
        else:
            print("\n=====Your order=====")
            for i in range(len(cart)):
                print(i + 1, cart[i][0], "-", cart[i][1], "sum")

            number = int(input("Which product to remove (0 - back): "))
            if number != 0:
                removed = cart.pop(number - 1)
                total = total - removed[1]
                print(removed[0], "removed. New total:", total, "sum")

                if len(cart) == 0:
                    print("Your order is empty. Back to categories.")
                else:
                    print("\n1 Go to categories")
                    print("2 Go to payment")
                    after = input("Choose: ")
                    if after == "2":
                        step = "2"

    if step == "2" and len(cart) == 0:
        print("Your order is empty. Choose a product first.")
        step = "0"

    if step == "2":
        print("\n=====Your order=====")
        for item in cart:
            print(item[0], "-", item[1], "sum")
        print("Total:", total, "sum")

        print("\n1 Cash")
        print("2 Card")
        method = input("Choose payment method: ")

        success = True

        if method == "1":
            money = int(input("Enter the amount you give: "))
            while money < total:
                print("Not enough money! You need", total - money, "sum more.")
                print("1 Try again")
                print("2 Cancel a product")
                answer = input("Choose: ")

                if answer == "2":
                    print("\n=====Your order=====")
                    for i in range(len(cart)):
                        print(i + 1, cart[i][0], "-", cart[i][1], "sum")

                    number = int(input("Which product to cancel: "))
                    removed = cart.pop(number - 1)
                    total = total - removed[1]
                    print(removed[0], "cancelled. New total:", total, "sum")

                    if total == 0:
                        print("Your order is empty. Continue shopping.")
                        success = False
                        break

                money = int(input("Enter the amount you give: "))

            if success:
                print("Your change:", money - total, "sum")

        if success:
            print("Payment successful! Thank you!")
            paid = True
