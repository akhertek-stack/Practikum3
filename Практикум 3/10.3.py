predydychiy = float(input())

tekychiy = float(input())
n = 0
while tekychiy != 0:
    if tekychiy < predydychiy:
        n += 1
    predydychiy = tekychiy
    tekychiy = float(input())

print(n)
