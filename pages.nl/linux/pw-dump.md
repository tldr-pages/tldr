# pw-dump

> Dump de huidige status van PipeWire als JSON, inclusief informatie over nodes, apparaten, modules, poorten en andere objecten.
> Zie ook: `pw-mon`.
> Meer informatie: <https://docs.pipewire.org/page_man_pw-dump_1.html>.

- Toon een JSON-weergave van de huidige status van de standaard PipeWire-instantie:

`pw-dump`

- Toon een JSON-weergave van een object:

`pw-dump {{object_id}}`

- Dump de huidige status en volg wijzigingen, waarbij de status opnieuw wordt getoond:

`pw-dump {{[-m|--monitor]}}`

- Dump de huidige status van een externe instantie naar een bestand:

`pw-dump {{[-r|--remote]}} {{remote_naam}} >{{pad/naar/dumpbestand.json}}`

- Stel een kleurconfiguratie in:

`pw-dump {{[-C|--color]}} {{never|always|auto}}`

- Toon de help:

`pw-dump {{[-h|--help]}}`
