from myprint import print

balance = 0

def create_account():
    global balance
    balance = 0
    print("account created successfully")

def deposit(amount):
    global balance
    if amount <= 0:
        raise ValueError("invalid deposit amount")
    balance += amount
    print("amount deposited")

def withdraw(amount):
    global balance
    if amount > balance:
        raise ValueError("insufficient balance")
    balance -= amount
    print("amount withdrawn")

def view_balance():
    print("current balance:", balance)

try:
    create_account()

    while True:
        choice = input("enter create deposit withdraw view exit: ")

        if choice == "create":
            create_account()
        elif choice == "deposit":
            amt = float(input("enter amount: "))
            deposit(amt)
        elif choice == "withdraw":
            amt = float(input("enter amount: "))
            withdraw(amt)
        elif choice == "view":
            view_balance()
        elif choice == "exit":
            break
        else:
            print("invalid choice")

except ValueError as e:
    print(e)
