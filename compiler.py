tokens = []

with open("code.b", "r") as code_file:
    tokens = code_file.read().split()

print(tokens)

with open("app.bc", "wb") as compiled:
    i = 0

    while i < len(tokens):
        token = tokens[i]

        if token == "END":
            compiled.write(b"\x00")
        elif token == "STR":
            compiled.write(b"\x01")
            i += 1

            if tokens[i] == "BYTE":
                compiled.write(b"\x00")
                i += 1

                compiled.write(int(tokens[i]).to_bytes())
                i += 1

                compiled.write(int(tokens[i]).to_bytes())
        elif token == "PRINT":
            compiled.write(b"\x02")
            i += 1

            compiled.write(int(tokens[i]).to_bytes())
        i += 1