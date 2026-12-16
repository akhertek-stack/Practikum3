n = int(input())

k = 0
for a in range(n + 1):
    for b in range(a, n + 1):
        k += a + b

print(k)
