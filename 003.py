from myprint import print

def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)

def lcm(a, b):
    return (a * b) // gcd(a, b)

a = int(input("enter first number: "))
b = int(input("enter second number: "))

print("gcd:", gcd(a, b))
print("lcm:", lcm(a, b))
