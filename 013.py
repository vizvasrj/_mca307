from myprint import print

customer = input("enter customer name: ")
items = int(input("enter number of items: "))

total = 0
details = ""

for i in range(items):
    name = input("enter item name: ")
    price = float(input("enter item price: "))
    total += price
    details += name + " " + str(price) + "\n"

with open("invoice.txt", "w") as f:
    f.write("customer name: " + customer + "\n")
    f.write("items:\n")
    f.write(details)
    f.write("total amount: " + str(total))

print("invoice generated and stored")
