with open('input3.txt', 'r') as f:
    with open('output3.txt', 'w') as f2:
        a=''
        for s in f:
            a=a+s[0]
        f2.write(a)