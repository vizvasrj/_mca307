from myprint import print

name = input("enter student name: ")
roll = input("enter roll number: ")

marks = []
subjects = int(input("enter number of subjects: "))

for i in range(subjects):
    marks.append(int(input("enter marks: ")))

total = sum(marks)
percentage = total / subjects

if percentage >= 90:
    grade = "a"
elif percentage >= 75:
    grade = "b"
elif percentage >= 60:
    grade = "c"
elif percentage >= 40:
    grade = "d"
else:
    grade = "f"

print("mark sheet")
print("student name:", name)
print("roll number:", roll)
print("total marks:", total)
print("percentage:", percentage)
print("grade:", grade)
