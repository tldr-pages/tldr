# rm

> Lösche Dateien oder Verzeichnisse.
> Siehe auch: `rmdir`, `trash`.
> Weitere Informationen: <https://www.gnu.org/software/coreutils/manual/html_node/rm-invocation.html>.

- Lösche bestimmte Dateien:

`rm {{pfad/zu/datei1 pfad/zu/datei2 ...}}`

- Lösche bestimmte Dateien und ignoriere nicht vorhandene:

`rm {{[-f|--force]}} {{pfad/zu/datei1 pfad/zu/datei2 ...}}`

- Lösche bestimmte Dateien und frage vor jedem Löschen interaktiv nach:

`rm {{[-i|--interactive]}} {{pfad/zu/datei1 pfad/zu/datei2 ...}}`

- Lösche bestimmte Dateien und gib zu jeder gelöschten Datei eine Meldung aus:

`rm {{[-v|--verbose]}} {{pfad/zu/datei1 pfad/zu/datei2 ...}}`

- Lösche bestimmte Dateien und Verzeichnisse rekursiv:

`rm {{[-r|--recursive]}} {{pfad/zu/datei_oder_verzeichnis1 pfad/zu/datei_oder_verzeichnis2 ...}}`

- Lösche leere Verzeichnisse (dies gilt als die sichere Methode):

`rm {{[-d|--dir]}} {{pfad/zu/verzeichnis}}`
