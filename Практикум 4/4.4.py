fin = open("input.txt", "r")
fout = open("output.txt", "w")

for line in fin:
    if len(line.strip()) > 20:
        fout.write(line)

fin.close()
fout.close()
