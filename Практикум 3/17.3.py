import math

x = float(input())
while True:
    x = math.sqrt(x)
    print(f"{x:.3f}")
    if x < 2:
        break
