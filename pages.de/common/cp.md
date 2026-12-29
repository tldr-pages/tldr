# cp

> Kopiere Dateien und Verzeichnisse.
> Weitere Informationen: <https://www.gnu.org/software/coreutils/manual/html_node/cp-invocation.html>.

- Kopiere eine Datei an einen anderen Ort:

`cp {{pfad/zu/quelldatei}} {{pfad/zu/zieldatei}}`

- Kopiere eine Datei in ein anderes Verzeichnis und behalte den Dateinamen bei:

`cp {{pfad/zu/quelldatei}} {{pfad/zu/übergeordnetem_zielverzeichnis}}`

- Kopiere den Inhalt eines Verzeichnisses rekursiv an einen anderen Ort (falls das Ziel bereits existiert, wird das Verzeichnis hineinkopiert):

`cp {{[-r|--recursive]}} {{pfad/zu/quellverzeichnis}} {{pfad/zu/zielverzeichnis}}`

- Kopiere ein Verzeichnis rekursiv im ausführlichen Modus (zeigt Dateien an, während sie kopiert werden) und behalte Berechtigungen, Zeitstempel und symbolische Links bei:

`cp {{[-vra|--verbose --recursive --archive]}} {{pfad/zu/quellverzeichnis}} {{pfad/zu/zielverzeichnis}}`

- Kopiere mehrere Dateien auf einmal in ein Verzeichnis:

`cp {{[-t|--target-directory]}} {{pfad/zu/zielverzeichnis}} {{pfad/zu/datei1 pfad/zu/datei2 ...}}`

- Kopiere alle Dateien mit einer bestimmten Dateiendung im interaktiven Modus an einen anderen Ort (fragt vor dem Überschreiben nach):

`cp {{[-i|--interactive]}} {{*.ext}} {{pfad/zu/zielverzeichnis}}`

- Folge symbolischen Links vor dem Kopieren:

`cp {{[-L|--dereference]}} {{link}} {{pfad/zu/zielverzeichnis}}`

- Übernimm den in der Befehlszeile angegebenen Pfad der Quelldateien und erstelle dabei fehlende Zwischenverzeichnisse:

`cp --parents {{quelle/pfad/zu/datei}} {{pfad/zu/zielverzeichnis}}`
