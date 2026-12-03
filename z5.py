try:
    with open("input.txt") as f:
        lines = f.readlines()
        s = [int(z.strip()) for z in lines]
        a = s[0]
        b = s[1]
        c = s[2]
        res = a / b + c
    with open("simple/output.txt", "w") as out_f:
        out_f.write(str(res))
except ValueError:
    with open("simple/output.txt", "w") as out_f:
        out_f.write('data error')
except ZeroDivisionError:
    with open("simple/output.txt", "w") as out_f:
        out_f.write('division by 0')