"""Assemble the educational 8-bit CPU's one-byte instructions."""

import argparse
from pathlib import Path

OPCODES = {
    "NOP": 0x00, "LDA": 0x10, "ADD": 0x20, "SUB": 0x30,
    "STA": 0x40, "LDI": 0x50, "JMP": 0x60, "JC": 0x70,
    "JZ": 0x80, "OUT": 0xE0, "HLT": 0xF0,
}
NO_OPERAND = {"NOP", "OUT", "HLT"}


def assemble(source):
    program = bytearray()
    for number, line in enumerate(source.splitlines(), 1):
        parts = line.split(";", 1)[0].split()
        if not parts:
            continue
        mnemonic = parts[0].upper()
        if mnemonic not in OPCODES:
            raise ValueError(f"line {number}: unknown instruction {mnemonic}")
        expected = 1 if mnemonic in NO_OPERAND else 2
        if len(parts) != expected:
            raise ValueError(f"line {number}: {mnemonic} expects {expected - 1} operand(s)")
        operand = 0
        if expected == 2:
            try:
                operand = int(parts[1], 16)
            except ValueError as exc:
                raise ValueError(f"line {number}: expected a hexadecimal operand") from exc
            if not 0 <= operand <= 15:
                raise ValueError(f"line {number}: operand must fit in four bits (0-F)")
        if len(program) == 16:
            raise ValueError(f"line {number}: program exceeds the 16-byte address space")
        program.append(OPCODES[mnemonic] | operand)
    return bytes(program)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="assembly source file")
    parser.add_argument("-o", "--output", type=Path, help="output binary path")
    args = parser.parse_args()
    try:
        program = assemble(args.source.read_text(encoding="utf-8"))
        output = args.output or args.source.with_suffix(".bin")
        output.write_bytes(program)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"error: {exc}\n")
    print(" ".join(f"0x{byte:02X}" for byte in program))


if __name__ == "__main__":
    main()
