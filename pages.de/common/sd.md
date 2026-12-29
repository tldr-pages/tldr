# sd

> Intuitives Suchen und Ersetzen.
> Weitere Informationen: <https://manned.org/sd>.

- Entferne Leerzeichen am Zeilenende mithilfe eines `regex` (Ausgabe auf `stdout`):

`{{echo 'lorem ipsum 23   '}} | sd '\s+$' ''`

- Ersetze Wörter mithilfe von Capture-Gruppen (Ausgabe auf `stdout`):

`{{echo 'cargo +nightly watch'}} | sd '(\w+)\s+\+(\w+)\s+(\w+)' 'cmd: $1, channel: $2, subcmd: $3'`

- Suchen und Ersetzen in einer bestimmten Datei (Ausgabe auf `stdout`):

`sd {{[-p|--preview]}} '{{window.fetch}}' '{{fetch}}' {{pfad/zu/datei.js}}`

- Suchen und Ersetzen in allen Dateien des aktuellen Projekts:

`find . -type f -exec sd '{{from "react"}}' '{{from "preact"}}' {} \;`
