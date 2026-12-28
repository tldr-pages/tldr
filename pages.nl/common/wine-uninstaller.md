# wine uninstaller

> Toon en verwijder Windows-applicaties die in een Wine-prefix zijn geïnstalleerd.
> Meer informatie: <https://gitlab.winehq.org/wine/wine/-/wikis/Commands>.

- Open het grafische dialoogvenster "Programma's toevoegen/verwijderen":

`wine uninstaller`

- Toon alle geïnstalleerde applicaties en hun registersleutels:

`wine uninstaller --list`

- Verwijder een specifieke applicatie op basis van zijn registersleutel:

`wine uninstaller --remove {{registersleutel}}`

- Toon de help:

`wine uninstaller --help`
