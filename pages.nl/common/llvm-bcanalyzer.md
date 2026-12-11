# llvm-bcanalyzer

> Analyseprogramma voor LLVM Bitcode (`.bc`).
> Meer informatie: <https://llvm.org/docs/CommandGuide/llvm-bcanalyzer.html>.

- Toon statistieken over een Bitcode-bestand:

`llvm-bcanalyzer {{pad/naar/bestand.bc}}`

- Toon een SGML-weergave en statistieken over een Bitcode-bestand:

`llvm-bcanalyzer -dump {{pad/naar/bestand.bc}}`

- Lees een Bitcode-bestand vanuit `stdin` en analyseer het:

`cat {{pad/naar/bestand.bc}} | llvm-bcanalyzer`
