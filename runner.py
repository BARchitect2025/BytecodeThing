class Var:
    def __init__(self, t, v):
        self.type = t
        self.value = v

bytecode = []

with open("app.bc", "rb") as code_file:
    while (byte := code_file.read(1)):
        bytecode.append(byte)

print(bytecode)

instructions = {
    b"\x00": "TERMINATE",
    b"\x01": "STORE",
    b"\x02": "PRINT"
}

types = {
    b"\x00": "BYTE",
    b"\x01": "SHORT",
    b"\x02": "INT"
}

mem = []

for i in range(256):
    mem.append("")

i = 0
while i < len(bytecode):
    instruction = instructions[bytecode[i]]

    if instruction == "TERMINATE":
        print("Terminating Program")
        break
    elif instruction == "STORE":
        i += 1
        t = types[bytecode[i]]

        i += 1
        if t == "BYTE":
            v = Var("BYTE", int.from_bytes(bytecode[i]))
            i += 1
            mem[int.from_bytes(bytecode[i])] = v
        elif t == "SHORT":
            val = int.from_bytes(bytecode[i])
            i += 1
            val = val << 8
            val += int.from_bytes(bytecode[i])
            mem.append(Var("SHORT", val))
        elif t == "INT":
            val = int.from_bytes(bytecode[i])
            i += 1
            val = val << 8
            val += int.from_bytes(bytecode[i])
            i += 1
            val = val << 8
            val += int.from_bytes(bytecode[i])
            i += 1
            val = val << 8
            val += int.from_bytes(bytecode[i])
            mem.append(Var("INT", val))
    elif instruction == "PRINT":
        i += 1
        print(mem[int.from_bytes(bytecode[i])].value)

    i += 1