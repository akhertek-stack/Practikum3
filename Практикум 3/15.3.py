n = int(input())

print(2)
for i in range(3, n + 1, 2):
    is_prime = True
    d = 3
    while d * d <= i:
        if i % d == 0:
            is_prime = False
            break
        d += 1
    if is_prime:
        print(i)
