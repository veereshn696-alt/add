# Simple Interest Calculator Program
P = 10000
R = 5
T = 3
SI = (P * R * T) / 100
CI = P * ((1 + R / 100) ** T) - P

print("Simple Interest: ₹", SI)
print("Compound Interest: ₹", round(CI, 2))
print("hlo")
