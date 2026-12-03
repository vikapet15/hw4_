import os
os.makedirs('simple', exist_ok=True)
out_path = os.path.join('simple', 'output.txt')
with open("input.txt", 'r') as f:
    with open(out_path, 'w') as out_f:
        lines = f.readlines()
        for i in range (1, len(lines),2):
            out_f.write(lines[i])

