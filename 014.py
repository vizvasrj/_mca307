from myprint import print

employees = [
    {"name": "rahul", "salary": 50000, "experience": 5},
    {"name": "amit", "salary": 30000, "experience": 2},
    {"name": "neha", "salary": 70000, "experience": 7},
    {"name": "priya", "salary": 40000, "experience": 3}
]

choice = input("enter search or sort: ")

if choice == "search":
    key = input("enter salary or experience: ")
    value = int(input("enter value: "))
    for emp in employees:
        if emp[key] == value:
            print(emp)

elif choice == "sort":
    key = input("enter salary or experience: ")
    employees.sort(key=lambda x: x[key])
    print(employees)

else:
    print("invalid choice")
