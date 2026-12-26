# fzf

> Interaktive Fuzzy-Suche für das Terminal.
> Siehe auch: `sk`.
> Weitere Informationen: <https://github.com/junegunn/fzf#usage>.

- Starte `fzf` für alle Dateien im angegebenen Verzeichnis:

`find {{pfad/zu/verzeichnis}} -type f | fzf`

- Starte `fzf` für laufende Prozesse:

`ps aux | fzf`

- Wähle mit `<Shift Tab>` mehrere Dateien aus und schreibe die Auswahl in eine Datei:

`find {{pfad/zu/verzeichnis}} -type f | fzf {{[-m|--multi]}} >{{pfad/zu/datei}}`

- Starte `fzf` mit einem vorgegebenen Suchbegriff:

`fzf {{[-q|--query]}} "{{suchanfrage}}"`

- Starte `fzf` für Einträge, die mit `core` beginnen und mit `go`, `rb` oder `py` enden:

`fzf {{[-q|--query]}} "^core go$ | rb$ | py$"`

- Starte `fzf` für Einträge, die `travis`, aber nicht `pyc` enthalten:

`fzf {{[-q|--query]}} '!pyc travis'`
