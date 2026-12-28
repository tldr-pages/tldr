# ack

> Ein Suchwerkzeug ähnlich wie `grep`, optimiert für Entwickler.
> Siehe auch: `rg`.
> Weitere Informationen: <https://beyondgrep.com/documentation/>.

- Durchsuche das aktuelle Verzeichnis rekursiv nach Dateien, die eine Zeichenkette oder einen regulären Ausdruck (`regex`) enthalten:

`ack "{{suchmuster}}"`

- Suche nach einem Muster ohne Berücksichtigung der Groß- und Kleinschreibung:

`ack {{[-i|--ignore-case]}} "{{suchmuster}}"`

- Suche nach Zeilen mit einem Muster und gib nur den passenden Text statt der ganzen Zeile aus:

`ack {{[-o|--output '$&']}} "{{suchmuster}}"`

- Beschränke die Suche auf Dateien eines bestimmten Typs:

`ack {{[-t|--type]}} {{ruby}} "{{suchmuster}}"`

- Schließe Dateien eines bestimmten Typs von der Suche aus:

`ack {{[-t|--type]}} no{{ruby}} "{{suchmuster}}"`

- Zähle die Gesamtanzahl der gefundenen Treffer:

`ack {{[-c|--count]}} {{[-h|--no-filename]}} "{{suchmuster}}"`

- Gib nur die Dateinamen und die Anzahl der Treffer pro Datei aus:

`ack {{[-c|--count]}} {{[-l|--files-with-matches]}} "{{suchmuster}}"`

- Liste alle Werte auf, die mit `--type` verwendet werden können:

`ack --help-types`
