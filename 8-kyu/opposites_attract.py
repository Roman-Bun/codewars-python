# Task: Opposites Attract
# Link: https://www.codewars.com/kata/555086d53eac039a2a000083/train/python
# Level: 8 kyu

def lovefunc( flower1, flower2 ):
    return (flower1 + flower2) % 2 != 0

print(lovefunc(2, 4))