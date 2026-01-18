from myprint import print

n = int(input("enter number: "))
print("using iteration:")
a, b = 0, 1
for i in range(n):
    print(a)
    a, b = b, a + b

print("-----")

def fib(n):
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)

print("using recursion:")
for i in range(n):
    print(fib(i))
