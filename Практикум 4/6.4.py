try:
    with open('input6.txt', 'r') as f:
        with open('output6.txt', 'w') as f2:
            s=f.readlines()
            if int(s[0])==len(s)-1:
                f2.write('YES')
            else:
                f2.write('NO')
except ValueError:
    print('ERROR')
