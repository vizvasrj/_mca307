from myprint import print

expenses = []
categories = {}

n = int(input("enter number of expenses: "))

for i in range(n):
    amount = float(input("enter amount: "))
    category = input("enter category: ")
    expenses.append(amount)
    categories[category] = categories.get(category, 0) + amount

print("total expense:", sum(expenses))
print("category wise spending:", categories)