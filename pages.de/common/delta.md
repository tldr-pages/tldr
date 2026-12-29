# delta

> Ein Viewer für Git- und `diff`-Ausgaben.
> Siehe auch: `diff`, `difft`.
> Weitere Informationen: <https://dandavison.github.io/delta/full---help-output.html>.

- Vergleiche Dateien oder Verzeichnisse:

`delta {{pfad/zu/alter_datei_oder_verzeichnis}} {{pfad/zu/neuer_datei_oder_verzeichnis}}`

- Vergleiche Dateien oder Verzeichnisse und zeige Zeilennummern an:

`delta {{[-n|--line-numbers]}} {{pfad/zu/alter_datei_oder_verzeichnis}} {{pfad/zu/neuer_datei_oder_verzeichnis}}`

- Vergleiche Dateien oder Verzeichnisse nebeneinander:

`delta {{[-s|--side-by-side]}} {{pfad/zu/alter_datei_oder_verzeichnis}} {{pfad/zu/neuer_datei_oder_verzeichnis}}`

- Vergleiche Dateien oder Verzeichnisse und ignoriere Git-Konfigurationseinstellungen:

`delta --no-gitconfig {{pfad/zu/alter_datei_oder_verzeichnis}} {{pfad/zu/neuer_datei_oder_verzeichnis}}`

- Vergleiche und stelle Commit-Hashes, Dateinamen und Zeilennummern als Hyperlinks gemäß der Hyperlink-Spezifikation für Terminal-Emulatoren dar:

`delta --hyperlinks {{pfad/zu/alter_datei_oder_verzeichnis}} {{pfad/zu/neuer_datei_oder_verzeichnis}}`

- Zeige die aktuellen Einstellungen an:

`delta --show-config`

- Zeige unterstützte Sprachen und zugehörige Dateiendungen an:

`delta --list-languages`
