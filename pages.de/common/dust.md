# dust

> Gibt einen schnellen Überblick darüber, welche Verzeichnisse Speicherplatz belegen.
> Siehe auch: `du`, `ncdu`.
> Weitere Informationen: <https://github.com/bootandy/dust#usage>.

- Zeige Informationen für das aktuelle Verzeichnis an:

`dust`

- Zeige Informationen für ein oder mehrere Verzeichnisse an:

`dust {{pfad/zu/verzeichnis1 pfad/zu/verzeichnis2 ...}}`

- Zeige 30 Verzeichnisse an (Standard ist 21):

`dust {{[-n|--number-of-lines]}} 30`

- Zeige Informationen für das aktuelle Verzeichnis bis zu einer Tiefe von 3 Ebenen an:

`dust {{[-d|--depth]}} 3`

- Zeige die größten Verzeichnisse oben in absteigender Reihenfolge an:

`dust {{[-r|--reverse]}}`

- Ignoriere eine Datei oder ein Verzeichnis:

`dust {{[-X|--ignore-directory]}} {{pfad/zu/datei_oder_verzeichnis}}`

- Blende Prozentbalken und Prozentwerte aus:

`dust {{[-b|--no-percent-bars]}}`
