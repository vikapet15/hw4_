with open("input.txt") as f:
    with open("output.txt", "w") as out_f:
        for line in f:
            if line.strip() != '100':
                out_f.write(line)