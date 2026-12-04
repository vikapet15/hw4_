try:
    with open("input.txt") as f:
        n = f.readline()
        n = int(n.strip())
        k = 0
        for line in f:
            k += 1
        if k == n:
            res = 'YES'
        else:
            res = 'NO'
except ValueError:
    res = 'ERROR'
with open("output.txt", "w") as out_f:
    out_f.write(res)
