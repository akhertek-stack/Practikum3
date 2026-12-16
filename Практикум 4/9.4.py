import os
if not os.path.exists('simple'):
    os.mkdir('simple')
with open('input9.txt', 'r') as f:
        with open('simple/output9.txt', 'w') as f2:
            a = f.readlines()
            for i in a[1::2]:
                f2.write(i)