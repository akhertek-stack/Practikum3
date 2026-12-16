with open('input7.txt','r') as f:
    s=f.readlines()
with open('input7.txt','w') as f:
    for i in s:
        if i.strip()!='100':
            f.write(i)
