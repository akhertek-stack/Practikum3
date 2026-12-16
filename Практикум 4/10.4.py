dm = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
def f(i):
    day, month = map(int, i.split('.'))
    return sum(dm[:month - 1]) + day
with open('input10.txt', 'r') as f1:
    a=f1.readlines()
dataseychas=a[0].strip()
nds = f(dataseychas)
n=int(a[1].strip())
with open('output10.txt', 'w') as f2:
    for x in a[2:2+n]:
        p=x.strip().split()
        nx = p[0]
        dx = p[1]
        ndx= f(dx)
        k = nds-ndx
        if k >3:
            f2.write(nx+ '\n')
