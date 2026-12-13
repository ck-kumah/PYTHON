# Hack Assembler

A Python assembler for the Hack computer, built as part of the Nand to Tetris course. It translates Hack assembly instructions into 16-bit machine code.

## Project files

- `Hack_Assembler.py` — reads and translates the assembly program.
- `Maxassembly.txt` — an example Hack assembly program.
- `Maxassembly.hack` — the translated machine code for that example.

## How it works

The assembler reads the input file, removes comments and blank lines, and processes the cleaned instructions in two passes.

### Proposed software architecture

The assembler can be understood as four cooperating parts:

1. **Parser** — reads and cleans each line, then identifies whether it is an A-instruction, a C-instruction, or a label. For C-instructions, it extracts the destination, computation, and jump fields.
2. **Symbol table** — stores predefined symbols and their addresses, then records labels and newly allocated variables.
3. **Code translator** — converts numeric addresses and C-instruction fields into their binary representations.
4. **Output writer** — writes each translated instruction as a 16-bit line in a `.hack` file.
