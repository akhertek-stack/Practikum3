f = open("input.txt", "r")
lines = f.readlines()
f.close()

f = open("input.txt", "w")
for line in lines:
    if int(line) != 100:
        f.write(line)
f.close()
