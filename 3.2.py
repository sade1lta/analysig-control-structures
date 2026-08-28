x = int(input('x: '))
y = int(input('y: '))

result = 1

while y > 0:
    if y % 2 == 0:
        y /= 2
        x = x**2
    else:
        y -= 1
        result *= x

print(result)