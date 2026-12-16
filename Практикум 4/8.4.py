dm = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

with open('input8.txt', 'r') as f:
    with open('output8.txt', 'w') as f2:
        i = 0
        k = 0
        s= 0
        for a in f:
            s=s+int(a)
            k=k+1
            if k == dm[i]:
                r = s/k
                f2.write(str(r) + '\n')
                i=i+1
                k=0
                s=0