# Task: Money, Money, Money
# Link: https://www.codewars.com/kata/563f037412e5ada593000114/train/python
# Level: 7 kyu

def calculate_years(principal, interest, tax, desired):
    years = 0
    while principal < desired:
        principal += principal * interest * (1 - tax)
        years += 1
    return years 

p = 1000
i = 0.05
t = 0.18
d = 1100

print(calculate_years(p, i, t, d))