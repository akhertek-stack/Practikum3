fin = open("input.txt", "r")

word = ""
for line in fin:
    if line != "":
        word += line[0]

fin.close()

fout = open("output.txt", "w")
fout.write(word)
fout.close()
