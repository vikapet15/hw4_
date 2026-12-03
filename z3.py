with open("input.txt") as f:
    with open("output.txt", "w") as out_f:
        s = ''
        for line in f:
            s += line[0]
        out_f.write(s)
