out = "data error"

try:
    with open("input.txt", "r") as f:
        a, b, c = [int(x) for x in f.read().split()]
    out = str(a / b + c)
except ZeroDivisionError:
    out = "division by 0"
except ValueError:
    pass

with open("output.txt", "w") as f:
    f.write(out)
