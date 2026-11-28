import sys
import os

COMP = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "!D": "0001101", "!A": "0110001",
    "-D": "0001111", "-A": "0110011", "D+1": "0011111", "A+1": "0110111",
    "D-1": "0001110", "A-1": "0110010", "D+A": "0000010", "D-A": "0010011",
    "A-D": "0000111", "D&A": "0000000", "D|A": "0010101",
    "M": "1110000", "!M": "1110001", "-M": "1110011", "M+1": "1110111",
    "M-1": "1110010", "D+M": "1000010", "D-M": "1010011", "M-D": "1000111",
    "D&M": "1000000", "D|M": "1010101",
}

DEST = {
    "": "000", "M": "001", "D": "010", "MD": "011", "DM": "011",
    "A": "100", "AM": "101", "MA": "101", "AD": "110", "DA": "110",
    "AMD": "111", "ADM": "111", "MAD": "111", "MDA": "111", "DAM": "111", "DMA": "111",
}

JUMP = {
    "": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111",
}

PREDEFINED = {
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576,
}
for i in range(16):
    PREDEFINED["R" + str(i)] = i


def clean_lines(path):
    lines = []
    with open(path) as f:
        for raw in f:
            line = raw.split("//")[0].replace(" ", "").replace("\t", "").strip()
            if line:
                lines.append(line)
    return lines


def first_pass(lines, symbols, labels):
    address = 0
    program = []
    for line in lines:
        if line.startswith("(") and line.endswith(")"):
            name = line[1:-1]
            symbols[name] = address
            labels[name] = address
        else:
            program.append(line)
            address += 1
    return program


def second_pass(program, symbols, variables):
    next_var = 16
    output = []
    for line in program:
        if line.startswith("@"):
            value = line[1:]
            if value.isdigit():
                number = int(value)
            else:
                if value not in symbols:
                    symbols[value] = next_var
                    variables[value] = next_var
                    next_var += 1
                number = symbols[value]
            output.append(format(number, "016b"))
        else:
            dest, comp, jump = "", line, ""
            if "=" in comp:
                dest, comp = comp.split("=", 1)
            if ";" in comp:
                comp, jump = comp.split(";", 1)
            output.append("111" + COMP[comp] + DEST[dest] + JUMP[jump])
    return output


def save_symbols(labels, variables, folder):
    with open(os.path.join(folder, "symbols.txt"), "w") as f:
        f.write("Name\tAddress\tType\n")
        for name, addr in sorted(labels.items(), key=lambda x: x[1]):
            f.write(name + "\t" + str(addr) + "\tLABEL\n")
        for name, addr in sorted(variables.items(), key=lambda x: x[1]):
            f.write(name + "\t" + str(addr) + "\tVARIABLE\n")


def assemble(path):
    symbols = dict(PREDEFINED)
    labels = {}
    variables = {}
    lines = clean_lines(path)
    program = first_pass(lines, symbols, labels)
    output = second_pass(program, symbols, variables)
    out_path = os.path.splitext(path)[0] + ".hack"
    with open(out_path, "w") as f:
        f.write("\n".join(output) + "\n")
    save_symbols(labels, variables, os.path.dirname(os.path.abspath(path)))
    print("Created " + out_path)
    print("Saved " + str(len(labels)) + " labels and " + str(len(variables)) + " variables to symbols.txt")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 assembler.py Prog.asm")
        sys.exit(1)
    assemble(sys.argv[1])