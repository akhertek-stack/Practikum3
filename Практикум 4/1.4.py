with open('input1.txt', 'r', encoding='utf-8') as f1:
    t = f1.read()
t2 = t.upper()
with open('output1.txt', 'w', encoding='utf-8') as f2:
    f2.write(t2)