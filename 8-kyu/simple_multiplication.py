# Task: Simple multiplication
# Link: https://www.codewars.com/kata/583710ccaa6717322c000105/train/python
# Level: 8 kyu

def simple_multiplication(number) :
    return number * 8 if number % 2 == 0 else number * 9

n = 2
print(simple_multiplication(n))