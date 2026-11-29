; Incrementing LED counter (instruction-set example, not a hardware test)
LDI 1      ; A <- 1
STA E      ; mem[E] <- 1
LDI 0      ; A <- 0
OUT        ; address 3: show A on LEDs
ADD E      ; A <- A + 1
JMP 3      ; repeat; 8-bit accumulator wraps at 256
