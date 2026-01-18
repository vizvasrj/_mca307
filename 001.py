from myprint import print

def is_armstrong(num):
    digits = str(num)
    power = len(digits)
    total = 0
    for d in digits:
        total += int(d) ** power
    return total == num

n = int(input("enter number: "))
if is_armstrong(n):
    print("armstrong number")
else:
    print("not an armstrong number")
