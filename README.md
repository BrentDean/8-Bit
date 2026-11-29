# 8-Bit Computer — From Digital Logic to a Custom PCB

I wanted to understand what actually happens when a computer executes an instruction. This project took me from studying registers, buses and control logic to designing a single-board 8-bit computer in KiCad, having the PCB fabricated, and soldering all of its components by hand.

The design builds on Ben Eater's educational 8-bit breadboard computer and adapts that architecture to a custom PCB.

![8-bit computer project](https://github.com/user-attachments/assets/160945aa-0196-4b6e-9c6c-54597b565c59)

## Computer architecture

The design follows a small SAP-style architecture with an 8-bit data bus, a 4-bit address space and microcoded control.

| Module | Purpose |
| --- | --- |
| Clock | Coordinates instruction sequencing |
| A/B registers and ALU | Store operands and perform arithmetic |
| Program counter | Selects the next instruction |
| Instruction register | Holds the opcode and operand |
| Memory address register and RAM | Select and store instructions and data |
| Control logic | Coordinates the datapath using microsteps and flags |
| Output register | Makes the accumulator result observable |

[View the complete schematic](hardware/schematics/8-Bit_Computer.pdf) · [Browse module schematics](hardware/schematics/) · [Instruction-set reference](ISA-Reference.md)

## PCB design and physical assembly

I completed schematic capture and PCB routing in KiCad. The board was fabricated in December 2025, and I subsequently completed soldering the components.

Moving from a breadboard-inspired architecture to a single PCB required thinking about physical interconnections, component selection, layout and power delivery, not just the logical behavior of the CPU.

![Components sourced for the board](https://github.com/user-attachments/assets/fbcfeaa9-a79d-4684-85a2-baaf29e83c57)

## Hardware bring-up

The assembled board underwent a brief initial power-on test. Current demand was higher than anticipated, exposing a power-delivery design limitation and shortening the test session. Sustained instruction execution has not yet been established.

The experience reinforced the importance of budgeting current and validating the electrical implementation alongside the logical design.

[Hardware documentation and build status](hardware/README.md)

## Supporting tools

I also built a small Python assembler to convert the 4-bit opcode and operand format into binary program images, and a breadboard EEPROM-programmer proof of concept using an Arduino Nano, 74HC595 shift registers and a ZIF socket. These tools support loading and inspecting programs for the CPU.

The EEPROM programmer and assembler remain separate prototypes; the complete integrated programming workflow is not yet established.

[Assembler and example programs](software/assembler/README.md) · [EEPROM reference material](datasheets/)

## Acknowledgements

- [Ben Eater's 8-bit computer](https://eater.net/8bit) provided the original SAP-style architecture and instruction format. His [Arduino EEPROM programmer](https://www.youtube.com/watch?v=K88pgWhEb1M) material informed the EEPROM and microcode approach.
- The single-board layout was influenced by the PCB work of [The-Invent0r](https://github.com/The-Invent0r/).

This is an independent, non-affiliated educational project.
