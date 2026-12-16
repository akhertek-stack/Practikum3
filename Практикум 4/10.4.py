fin = open("input.txt", "r")
lines = fin.read().splitlines()
fin.close()

cum = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]

def day_of_year(date_str):
    d, m = date_str.split(".")
    return cum[int(m) - 1] + int(d)

today = day_of_year(lines[0])
n = int(lines[1])

fout = open("output.txt", "w")
for i in range(2, 2 + n):
    parts = lines[i].split()
    cell = parts[0]
    stored = day_of_year(parts[1])
    if today - stored > 3:
        fout.write(cell + "\n")
fout.close()
