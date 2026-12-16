fin = open("input.txt", "r")
fout = open("output.txt", "w")

for line in fin:
    if line != "" and line[0] in "Aa":
        fout.write(line)

fin.close()
fout.close()
