# rg

> Ripgrep, ein rekursives zeilenorientiertes Suchwerkzeug.
> Ziel ist es, eine schnellere Alternative zu `grep` zu sein.
> Weitere Informationen: <https://github.com/BurntSushi/ripgrep/blob/master/GUIDE.md>.

- Durchsuche das aktuelle Verzeichnis rekursiv nach einem Muster (`regex`):

`rg {{muster}}`

- Durchsuche eine Datei oder ein Verzeichnis rekursiv nach einem Muster:

`rg {{muster}} {{pfad/zu/datei_oder_verzeichnis}}`

- Suche nach einer wörtlichen Zeichenkette:

`rg {{[-F|--fixed-strings]}} -- {{zeichenkette}}`

- Schließe versteckte Dateien und in `.gitignore` aufgeführte Einträge ein:

`rg {{[-.|--hidden]}} --no-ignore {{muster}}`

- Durchsuche nur Dateien, die dem `glob`-Muster entsprechen (z. B. `README.*`, verwende `!dateiname_muster` zum Ausschließen):

`rg {{muster}} {{[-g|--glob]}} '{{dateiname_glob_muster}}'`

- Liste Dateinamen im aktuellen Verzeichnis rekursiv auf und hebe Treffer für ein Muster hervor:

`rg --files | rg {{[--passthru|--passthrough]}} {{muster}}`

- Liste nur Dateien mit Treffern auf (nützlich für Weiterleitung an andere Befehle):

`rg {{[-l|--files-with-matches]}} {{muster}}`

- Zeige Zeilen an, die nicht dem Muster entsprechen:

`rg {{[-v|--invert-match]}} {{muster}}`
