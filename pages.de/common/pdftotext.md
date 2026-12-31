# pdftotext

> Konvertiere PDF Dateien zum plain text Format.
> Weitere Informationen: <https://www.xpdfreader.com/pdftotext-man.html>.

- Konvertiere eine PDF-Datei zu plain text und gib sie über die Standardausgabe aus:

`pdftotext {{pfad/zu/datei.pdf}} -`

- Konvertiere eine PDF-Datei zu plain text und speichere sie als `.txt`-Datei mit demselben Namen:

`pdftotext {{pfad/zu/datei.pdf}}`

- Konvertiere eine PDF-Datei zu plain text und erhalte das Layout:

`pdftotext -layout {{pfad/zu/datei.pdf}}`

- Konvertiere eine PDF-Datei zu plain text und speichere sie in einer bestimmten Datei:

`pdftotext {{pfad/zu/quelldatei.pdf}} {{pfad/zu/zieldatei.txt}}`

- Konvertiere Seite 2, 3 und 4 einer PDF-Datei zu plain text und speichere sie in einer bestimmten Datei:

`pdftotext -f 2 -l 4 {{pfad/zu/quelldatei.pdf}} {{pfad/zu/zieldatei.txt}}`
