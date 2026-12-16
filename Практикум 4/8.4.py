fin = open("input.txt", "r")
days = [int(line) for line in fin]
fin.close()

month_days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

fout = open("output.txt", "w")
start = 0
for m in month_days:
    month_data = days[start:start + m]
    avg = sum(month_data) / len(month_data)
    fout.write(str(avg) + "\n")
    start += m
fout.close()
