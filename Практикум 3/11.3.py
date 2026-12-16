result = int(input())

best = result
while result != -1:
    if result > best:
        best = result
    result = int(input())

print(best)
