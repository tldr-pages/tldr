# pdftotext

> Konvertiere PDF Dateien zum plain text Format.
> Weitere Informationen: <https://www.xpdfreader.com/pdftotext-man.html>.

- Konvertiere `datei.pdf` zu plain text und gib sie über die Standardausgabe aus:

`pdftotext {{pfad/zu/datei.pdf}} -`

- Konvertiere `datei.pdf` zu plain text und speichere sie als `datei.txt`:

`pdftotext {{pfad/zu/datei.pdf}}`

- Konvertiere `datei.pdf` zu plain text und erhalte das Layout:

`pdftotext -layout {{pfad/zu/datei.pdf}}`

- Konvertiere `quelldatei.pdf` zu plain text und speichere sie als `zieldatei.txt`:

`pdftotext {{pfad/zu/quelldatei.pdf}} {{pfad/zu/zieldatei.txt}}`

- Konvertiere Seite 2, 3 und 4 von `quelldatei.pdf` zu plain text und speichere sie als `zieldatei.txt`:

`pdftotext -f 2 -l 4 {{pfad/zu/quelldatei.pdf}} {{pfad/zu/zieldatei.txt}}`
