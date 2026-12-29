# mv

> Verschiebe Dateien und Verzeichnisse oder benenne sie um.
> Weitere Informationen: <https://www.gnu.org/software/coreutils/manual/html_node/mv-invocation.html>.

- Benenne eine Datei oder ein Verzeichnis um, wenn das Ziel kein bestehendes Verzeichnis ist:

`mv {{pfad/zu/quelle}} {{pfad/zu/ziel}}`

- Verschiebe eine Datei oder ein Verzeichnis in ein bestehendes Verzeichnis:

`mv {{pfad/zu/quelle}} {{pfad/zu/bestehendem_verzeichnis}}`

- Verschiebe mehrere Dateien in ein bestehendes Verzeichnis und behalte die Dateinamen bei:

`mv {{pfad/zu/quelle1 pfad/zu/quelle2 ...}} {{pfad/zu/bestehendem_verzeichnis}}`

- Frage vor dem Überschreiben bestehender Dateien nicht nach einer Bestätigung:

`mv {{[-f|--force]}} {{pfad/zu/quelle}} {{pfad/zu/ziel}}`

- Frage vor dem Überschreiben bestehender Dateien interaktiv nach einer Bestätigung, unabhängig von den Dateiberechtigungen:

`mv {{[-i|--interactive]}} {{pfad/zu/quelle}} {{pfad/zu/ziel}}`

- Überschreibe keine bestehenden Dateien am Ziel:

`mv {{[-n|--no-clobber]}} {{pfad/zu/quelle}} {{pfad/zu/ziel}}`

- Verschiebe Dateien im ausführlichen Modus und zeige sie nach dem Verschieben an:

`mv {{[-v|--verbose]}} {{pfad/zu/quelle}} {{pfad/zu/ziel}}`

- Gib das Zielverzeichnis vorab an, um die zu verschiebenden Dateien mit externen Werkzeugen zusammenzustellen:

`{{find /var/log -type f -name '*.log' -print0}} | {{xargs -0}} mv {{[-t|--target-directory]}} {{pfad/zu/zielverzeichnis}}`
