from myprint import print

filename = input("enter file name: ")

with open(filename, "r") as f:
    words = f.read().lower().split()

frequency = {}

for w in words:
    frequency[w] = frequency.get(w, 0) + 1

print("total words:", len(words))
print("word frequency:", frequency)
print("most common word:", max(frequency, key=frequency.get))