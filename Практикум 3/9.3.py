n, k, r = map(int, input().split())

dlina = n
day = 1
while dlina < r:
    dlina = dlina * (100 + k) / 100
    day += 1

print(day)
