try:
    with open('input5.txt', 'r') as f:
        with open('output5.txt', 'w') as f2:
            c=f.readlines()
            a=int(c[0].strip())
            b=int(c[1].strip())
            d=int(c[2].strip())
            r=a/b+d
            f2.write(str(r))
except ValueError:
    print("Ошибка: введите числовое значение.")
except ZeroDivisionError:
    print("Ошибка: число не может быть равно нулю")
