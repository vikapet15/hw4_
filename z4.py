with open("input.txt") as f:
    with open("output.txt", "w") as out_f:
        for line in f:
            if len(line.strip()) > 20:
                out_f.write(line)