# fd

> Findet Einträge im Dateisystem.
> Siehe auch: `find`, `regex`.
> Weitere Informationen: <https://github.com/sharkdp/fd#command-line-options>.

- Suche rekursiv im aktuellen Verzeichnis nach Dateien, die einem bestimmten Muster entsprechen:

`fd "{{regex}}"`

- Suche Dateien in einem bestimmten Verzeichnis:

`fd "{{regex}}" {{pfad/zu/verzeichnis}}`

- Suche Dateien mit einer bestimmten Dateiendung:

`fd {{[-e|--extension]}} {{txt}}`

- Suche nur Verzeichnisse, die einem bestimmten Muster entsprechen:

`fd "{{regex}}" {{[-t|--type]}} {{[d|directory]}}`

- Beziehe ignorierte und versteckte Dateien in die Suche ein:

`fd "{{regex}}" {{[-HI|--hidden --no-ignore]}}`

- Schließe Dateien aus, die einem bestimmten `glob`-Muster entsprechen:

`fd "{{regex}}" {{[-E|--exclude]}} {{glob}}`

- Führe einen Befehl für jedes Suchergebnis aus:

`fd "{{regex}}" {{[-x|--exec]}} {{befehl}}`

- Suche Dateien nur im aktuellen Verzeichnis:

`fd "{{regex}}" {{[-d|--max-depth]}} 1`
