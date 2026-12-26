# llvm-mc

> LLVM Machine Code Playground. Biedt een set hulpmiddelen voor het werken met LLVM-machinecode.
> Onderdeel van LLVM.
> Meer informatie: <https://llvm.org/docs/CommandGuide/llvm-mc.html>.

- Assembleer een assemblycodebestand naar een objectbestand met machinecode:

`llvm-mc --filetype=obj -o {{pad/naar/uitvoer.o}} {{pad/naar/invoer.s}}`

- Disassembleer een objectbestand met machinecode naar een assemblycodebestand:

`llvm-mc --disassemble -o {{pad/naar/uitvoer.s}} {{pad/naar/invoer.o}}`

- Compileer een LLVM-bitcodebestand naar assemblycode:

`llvm-mc -o {{pad/naar/uitvoer.s}} {{pad/naar/invoer.bc}}`

- Assembleer assemblycode vanuit `stdin` en toon de codering op `stdout`:

`echo "{{addl %eax, %ebx}}" | llvm-mc -show-encoding -show-inst`

- Disassembleer machinecode vanuit `stdin` voor de opgegeven triple:

`echo "{{0xCD 0x21}}" | llvm-mc --disassemble -triple={{doelnaam}}`
