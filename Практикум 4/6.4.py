fin = open("input.txt", "r")
lines = fin.readlines()
fin.close()

out = "ERROR"
try:
    n = int(lines[0].strip())
    count = len(lines) - 1
    if count == n:
        out = "YES"
    else:
        out = "NO"
except ValueError:
    out = "ERROR"

fout = open("output.txt", "w")
fout.write(out)
fout.close()
