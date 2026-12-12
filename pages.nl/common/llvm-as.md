# llvm-as

> Assembler van LLVM Intermediate Representation (`.ll`) naar Bitcode (`.bc`).
> Meer informatie: <https://llvm.org/docs/CommandGuide/llvm-as.html>.

- Assembleer een IR-bestand:

`llvm-as -o {{pad/naar/uit.bc}} {{pad/naar/bron.ll}}`

- Assembleer een IR-bestand en voeg een modulehash toe aan het geproduceerde Bitcode-bestand:

`llvm-as --module-hash -o {{pad/naar/uit.bc}} {{pad/naar/bron.ll}}`

- Lees een IR-bestand vanuit `stdin` en assembleer het:

`cat {{pad/naar/bron.ll}} | llvm-as -o {{pad/naar/uit.bc}}`
