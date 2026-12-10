# llvm-dis

> Converteer LLVM-bitcodebestanden naar voor mensen leesbare LLVM Intermediate Representation (IR).
> Meer informatie: <https://www.llvm.org/docs/CommandGuide/llvm-dis.html>.

- Converteer een bitcodebestand naar LLVM IR en schrijf het resultaat naar `stdout`:

`llvm-dis {{pad/naar/invoer.bc}} -o -`

- Converteer een bitcodebestand naar een LLVM IR-bestand met dezelfde bestandsnaam:

`llvm-dis {{pad/naar/bestand.bc}}`

- Converteer een bitcodebestand naar LLVM IR en schrijf het resultaat naar het opgegeven bestand:

`llvm-dis {{pad/naar/invoer.bc}} -o {{pad/naar/uitvoer.ll}}`
