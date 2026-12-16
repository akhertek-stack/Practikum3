import os

os.makedirs("simple", exist_ok=True)

fin = open("input.txt", "r")
lines = fin.readlines()
fin.close()

fout = open("simple/output.txt", "w")
for i in range(len(lines)):
    if (i + 1) % 2 == 0:
        fout.write(lines[i])
fout.close()
