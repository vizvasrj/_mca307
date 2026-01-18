from myprint import print

attendance = {}
n = int(input("enter number of students: "))

for i in range(n):
    name = input("enter student name: ")
    percent = float(input("enter attendance percentage: "))
    attendance[name] = percent

print("students with less than seventy five percent attendance")

for name, percent in attendance.items():
    if percent < 75:
        print(name, percent)