f = open("input.txt", "r")
text = f.read()
f.close()

text = text.upper()

f = open("output.txt", "w")
f.write(text)
f.close()
