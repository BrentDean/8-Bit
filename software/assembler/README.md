# Supporting ROM tooling

This small Python assembler translates the computer's instruction mnemonics into one-byte instructions (a four-bit opcode and a four-bit operand). It is a supporting tool for the [physical CPU project](../../README.md), not a full integrated EEPROM programming system.

See the [instruction-set reference](../../ISA-Reference.md) and [example programs](../examples/).

The existing assembler reads `program.asm` from its working directory and writes `program.bin` while printing the encoded bytes. Microcode ROM generation and tighter Arduino integration are separate potential extensions.
