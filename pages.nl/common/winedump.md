# winedump

> Dump de inhoud van Windows-binaries (PE, NE, enz.), demangle C++-symbolen en genereer Wine-`.spec`-bestanden.
> Meer informatie: <https://manned.org/winedump>.

- Dump de inhoud van een PE-bestand, DLL of uitvoerbaar bestand:

`winedump dump {{pad/naar/bestand.dll}}`

- Dump alleen de informatie in de bestandskop ([f]):

`winedump dump -f {{pad/naar/bestand.dll}}`

- Dump een specifieke sectie, zoals de import- of exporttabel:

`winedump dump -j {{import|export}} {{pad/naar/bestand.dll}}`

- Demangle een C++-symbool (MSVC-gemangled):

`winedump sym {{gemangled_symbool}}`

- Genereer een `.spec`-bestand en stub-implementatiecode uit een DLL:

`winedump spec {{pad/naar/bestand.dll}}`

- Toon de help:

`winedump -h`
