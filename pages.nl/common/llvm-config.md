# llvm-config

> Haal verschillende configuratie-informatie op die nodig is om programma's te compileren die LLVM gebruiken.
> Wordt meestal aangeroepen vanuit buildsystemen, zoals in Makefiles of configure-scripts.
> Meer informatie: <https://llvm.org/docs/CommandGuide/llvm-config.html>.

- Compileer en link een op LLVM gebaseerd programma:

`clang++ $(llvm-config --cxxflags --ldflags --libs) --output {{pad/naar/uitvoerbaar_bestand}} {{pad/naar/bron.cc}}`

- Toon de `PREFIX` van je LLVM-installatie:

`llvm-config --prefix`

- Toon alle doelen die door je LLVM-build worden ondersteund:

`llvm-config --targets-built`
