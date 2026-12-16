x = int(input())

count = 0
a = 1
while a * a <= x:
    b = a
    while a * a + b * b <= x:
        if a * a + b * b == x:
            count += 1
        b += 1
    a += 1

print(count)
