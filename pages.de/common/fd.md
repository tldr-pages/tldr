# fd

> Suche nach Einträgen im Dateisystem.
> Siehe auch: `find`, `regex`.
> Weitere Informationen: <https://github.com/sharkdp/fd#command-line-options>.

- Suche im aktuellen Verzeichnis und allen Unterverzeichnissen nach Dateien, die einem bestimmten Muster entsprechen:

`fd "{{regex}}"`

- Suche in einem bestimmten Verzeichnis nach Dateien:

`fd "{{regex}}" {{pfad/zu/verzeichnis}}`

- Suche nach Dateien mit einer bestimmten Endung:

`fd {{[-e|--extension]}} {{txt}}`

- Suche nur nach Verzeichnissen, die einem bestimmten Muster entsprechen:

`fd "{{regex}}" {{[-t|--type]}} {{[d|directory]}}`

- Suche auch nach ignorierten und versteckten Dateien:

`fd "{{regex}}" {{[-HI|--hidden --no-ignore]}}`

- Schließe Dateien aus, die einem bestimmten `glob`-Muster entsprechen:

`fd "{{regex}}" {{[-E|--exclude]}} {{glob}}`

- Führe für jedes Suchergebnis einen Befehl aus:

`fd "{{regex}}" {{[-x|--exec]}} {{befehl}}`

- Suche nur im aktuellen Verzeichnis nach Dateien:

`fd "{{regex}}" {{[-d|--max-depth]}} 1`
