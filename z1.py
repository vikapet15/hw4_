with open("input.txt", "r", encoding='utf-8') as f:
    st = f.read()
with open("output.txt", "w", encoding='utf-8') as out_f:
    out_f.write(st.upper())
