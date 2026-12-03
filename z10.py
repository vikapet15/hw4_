days = [31,28,31,30,31,30,31,31,30,31,30,31]
with open ("input.txt", "r") as f:
    lines = f.readlines()
    tek_date = lines[0].strip()
    tk_d,tk_m = map(int, tek_date.split('.'))
    num_d = sum(days[:tk_m-1]) + tk_d
    N =int(lines[1])
    with open( "output.txt", "w") as out_f:
        for i in range(2,2+N):
            st = lines[i].strip().split()
            num = int(st[0])
            dt_d,dt_m = map(int, st[1].split('.'))
            num_dt = sum(days[:dt_m-1]) + dt_d
            if num_d - num_dt > 3:
                out_f.write(str(num)+'\n')

