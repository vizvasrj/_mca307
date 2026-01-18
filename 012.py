from myprint import print

cart = {}

while True:
    try:
        choice = input("enter add remove view or exit: ")

        if choice == "add":
            product = input("enter product name: ")
            price = float(input("enter price: "))
            cart[product] = cart.get(product, 0) + price
            print("product added")

        elif choice == "remove":
            product = input("enter product name: ")
            if product in cart:
                del cart[product]
                print("product removed")
            else:
                print("product not found")

        elif choice == "view":
            total = sum(cart.values())
            if total > 2000:
                total = total * 0.9
                print("discount applied")
            print("cart items:", cart)
            print("total price:", total)

        elif choice == "exit":
            break

        else:
            print("invalid choice")
    except ValueError:
        print("invalid input")
    except Exception as e:
        print("error:", e)