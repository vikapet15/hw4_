with open("input.txt") as f:
    with open("output.txt", "w") as out_f:
        days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        for d in days:
            cnt_d = 1
            s = 0
            while cnt_d <= d:
                line = f.readline()
                s += int(line.strip())
                cnt_d += 1
            sr = s / d
            out_f.write(f'{sr}\n')
