# grep

> Finde Muster in Dateien mithilfe von regulären Ausdrücken.
> Siehe auch: `rg`, `regex`.
> Weitere Informationen: <https://www.gnu.org/software/grep/manual/grep.html>.

- Suche nach einem Muster in Dateien:

`grep "{{suchmuster}}" {{pfad/zu/datei1 pfad/zu/datei2 ...}}`

- Suche nach einer exakten Zeichenkette (deaktiviert reguläre Ausdrücke):

`grep {{[-F|--fixed-strings]}} "{{exakte_zeichenkette}}" {{pfad/zu/datei}}`

- Suche rekursiv in allen Dateien eines Verzeichnisses nach einem Muster und ignoriere Binärdateien:

`grep {{[-rI|--recursive --binary-files=without-match]}} "{{suchmuster}}" {{pfad/zu/verzeichnis}}`

- Gib 3 Zeilen Kontext um ([C]ontext), vor ([B]efore) oder nach ([A]fter) jedem Treffer aus:

`grep {{--context|--before-context|--after-context}} 3 "{{suchmuster}}" {{pfad/zu/datei}}`

- Gib Dateinamen und Zeilennummer zu jedem Treffer farbig aus:

`grep {{[-Hn|--with-filename --line-number]}} --color=always "{{suchmuster}}" {{pfad/zu/datei}}`

- Gib nur den übereinstimmenden Text aus:

`grep {{[-o|--only-matching]}} "{{suchmuster}}" {{pfad/zu/datei}}`

- Lies Daten von `stdin` und gib Zeilen, die einem Muster entsprechen, nicht aus:

`cat {{pfad/zu/datei}} | grep {{[-v|--invert-match]}} "{{suchmuster}}"`

- Verwende erweiterte reguläre Ausdrücke (unterstützt `?`, `+`, `{}`, `()` und `|`) ohne Beachtung der Groß- und Kleinschreibung:

`grep {{[-Ei|--extended-regexp --ignore-case]}} "{{suchmuster}}" {{pfad/zu/datei}}`
