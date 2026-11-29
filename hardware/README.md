# Hardware design and assembly

The computer is an educational 8-bit CPU adapted from Ben Eater's breadboard architecture to a single PCB.

## Build status

- Schematic capture and PCB routing completed in KiCad.
- PCB fabricated in December 2025.
- Components sourced and soldered; physical assembly completed.
- Brief initial power-on testing performed.
- Higher-than-anticipated current demand limited sustained testing. Further power-delivery review and instruction-execution validation remain to be completed.

The public repository currently contains exported schematic PDFs rather than the original editable KiCad project.

## Schematics

[Complete system schematic](schematics/8-Bit_Computer.pdf)

| Module | Schematic |
| --- | --- |
| Clock | [Clock module](schematics/Clock_Module.pdf) |
| Arithmetic | [ALU](schematics/ALU.pdf) |
| Registers | [A](schematics/A_Register.pdf), [B](schematics/B_Register.pdf) |
| Control | [Control logic](schematics/Control_Logic.pdf), [instruction register](schematics/Instruction_Register.pdf) |
| Memory | [MAR](schematics/MAR.pdf), [RAM](schematics/RAM.pdf) |
| Sequencing and output | [Program counter](schematics/Program_Counter.pdf), [output](schematics/Output.pdf) |

## Supporting EEPROM programmer

The breadboard programmer proof of concept uses an Arduino Nano, 74HC595 shift registers, a ZIF socket and an AT28C64 EEPROM. The intended workflow is to present address and data, control the EEPROM read/write signals, and verify the programmed value by reading it back.

![Breadboard EEPROM programmer](https://github.com/user-attachments/assets/ed122e92-34ca-4568-861b-e0bb1d2ac3df)

See the [assembler documentation](../software/assembler/README.md) and [device references](../datasheets/) for the associated software and datasheets.
