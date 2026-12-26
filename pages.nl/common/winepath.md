# winepath

> Converteer bestandspaden tussen Windows- en Unix-formaten voor een Wine-prefix.
> Meer informatie: <https://manned.org/winepath>.

- Converteer een Windows-pad naar een Unix-pad:

`winepath {{[-u|--unix]}} '{{C:\pad\naar\bestand}}'`

- Converteer een Unix-pad naar een lang Windows-pad:

`winepath {{[-w|--windows]}} {{pad/naar/bestand}}`

- Converteer een kort (8.3) Windows-pad van een bestaand bestand naar de lange vorm:

`winepath {{[-l|--long]}} '{{C:\PROGRA~1}}'`

- Converteer een lang Windows-pad van een bestaand bestand naar de korte (8.3) vorm:

`winepath {{[-s|--short]}} '{{C:\Program Files}}'`

- Scheid uitvoerpaden met een nulteken in plaats van een nieuwe regel:

`winepath {{[-u|--unix]}} -0 {{pad1 pad2 ...}}`

- Toon de help:

`winepath {{[-h|--help]}}`
