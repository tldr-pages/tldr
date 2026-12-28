# pw-container

> Voer een programma uit in een nieuwe beveiligingscontext.
> Meer informatie: <https://docs.pipewire.org/page_man_pw-container_1.html>.

- Maak een nieuwe beveiligingscontext aan en toon het socketadres op `stdout`:

`pw-container`

- Voer een specifiek programma uit binnen een nieuwe beveiligingscontext:

`pw-container {{commando}} {{argument1 argument2 ...}}`

- Voer een programma uit en verbind met een specifieke externe PipeWire-instantie:

`pw-container {{[-r|--remote]}} {{remote_instantie_naam}} {{commando}}`

- Voer een programma uit in een nieuwe context met specifieke eigenschappen via een JSON-object:

`pw-container {{[-P|--properties]}} '{{{"key": "value"}}}' {{commando}}`

- Toon de help:

`pw-container {{[-h|--help]}}`
