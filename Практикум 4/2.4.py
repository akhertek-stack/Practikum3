with open('input2.txt', 'r') as f:
    with open('output2.txt', 'w') as f2:
        for s in f:
            if s[0]=='A'or s[0]=='a':
                f2.write(s)