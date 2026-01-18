from myprint import print

data = []
n = int(input("enter number of records: "))

for i in range(n):
    data.append(input("enter record: "))

unique = []
seen = set()

for item in data:
    if item not in seen:
        unique.append(item)
        seen.add(item)

print("records after removing duplicates")
print(unique)
