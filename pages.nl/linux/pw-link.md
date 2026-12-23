# pw-link

> Beheer koppelingen tussen poorten in PipeWire.
> Meer informatie: <https://gitlab.freedesktop.org/pipewire/pipewire/-/wikis/Virtual-Devices>.

- Toon alle audio-uitvoer- en -invoerpoorten met hun ID's:

`pw-link {{[-oiI|--output --input --id]}}`

- Maak een koppeling tussen een uitvoer- en een invoerpoort:

`pw-link {{uitvoerpoort_naam}} {{invoerpoort_naam}}`

- Ontkoppel twee poorten:

`pw-link {{[-d|--disconnect]}} {{uitvoerpoort_naam}} {{invoerpoort_naam}}`

- Toon alle koppelingen met hun ID's:

`pw-link {{[-lI|--links --id]}}`

- Toon de help:

`pw-link {{[-h|--help]}}`
