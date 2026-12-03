with open("input.txt") as f:
    with open("output.txt","w") as out_f:
        for line in f:
            line1 = line.strip().lower()
            if line1 and line1[0] == 'a':
                out_f.write(line)
