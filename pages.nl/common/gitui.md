# gitui

> Een lichtgewicht TUI voor Git die alleen met het toetsenbord werkt.
> Zie ook: `tig`, `git-gui`.
> Meer informatie: <https://github.com/gitui-org/gitui>.

- Start `gitui` voor de repository in de huidige map:

`gitui`

- Geef de bestandsnaam op van het kleurenthema dat uit de configuratiemap wordt geladen (standaard `theme.ron`):

`gitui {{[-t|--theme]}} {{thema2.ron}}`

- Sla de loguitvoer op in een specifiek bestand:

`gitui --logfile {{pad/naar/bestand}}`

- Inspecteer een specifiek bestand in de repository in de huidige map:

`gitui {{[-f|--file]}} {{pad/naar/bestand}}`

- Gebruik een op notify gebaseerde bestandssysteemwatcher in plaats van een op ticks gebaseerde update:

`gitui --watcher`

- Genereer een bugrapport:

`gitui --bugreport`

- Gebruik een specifieke Git-map:

`gitui {{[-d|--directory]}} {{pad/naar/map}}`

- Gebruik een specifieke werkmap:

`gitui {{[-w|--workdir]}} {{pad/naar/map}}`
