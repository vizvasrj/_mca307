from myprint import print

def calculate_emi(p, r, t):
    r = r / (12 * 100)
    t = t * 12
    emi = (p * r * (1 + r) ** t) / ((1 + r) ** t - 1)
    return emi

p = float(input("loan amount: "))
r = float(input("interest rate: "))
t = int(input("tenure in years: "))

print("emi:", calculate_emi(p, r, t))
