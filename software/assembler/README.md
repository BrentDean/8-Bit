# Supporting ROM tooling

This small Python assembler translates the computer's instruction mnemonics into one-byte instructions (a four-bit opcode and a four-bit operand). It is a supporting tool for the [physical CPU project](../../README.md), not a full integrated EEPROM programming system.

## Assemble an example

From the repository root, with Python 3:

```sh
python3 software/assembler/OpCodeAssembler.py software/examples/program.asm -o /tmp/program.bin
```

Expected bytes: `51 4E 50 E0 2E 63`.

The assembler accepts hexadecimal operands from 0 to F, strips semicolon comments, rejects invalid instructions and operands, and limits the program image to 16 bytes. The example illustrates the ISA's intended counting loop; it has not been verified on the assembled PCB. The example assumes a writable data location at address E.

Run the standard-library tests:

```sh
python3 -m unittest discover -s tests -v
```

[Instruction-set reference](../../ISA-Reference.md) · [Example source](../examples/program.asm) · [Hardware documentation](../../hardware/README.md)

Microcode ROM generation and tighter Arduino integration are separate potential extensions.
