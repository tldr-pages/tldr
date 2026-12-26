# 7zr

> Ein eigenständiger Archivierer mit hoher Kompressionsrate.
> Ähnlich wie `7z`, unterstützt aber nur das 7z-Format und ist nur für `zstd`-komprimierte Dateien einfacher.
> Weitere Informationen: <https://manned.org/7zr>.

- [a]rchiviere eine Datei oder ein Verzeichnis:

`7zr a {{pfad/zu/archiv.7z}} {{pfad/zu/datei_oder_verzeichnis}}`

- E[x]trahiere ein Archiv und behalte die originale Verzeichnisstruktur bei:

`7zr x {{pfad/zu/archiv.7z}}`

- E[x]trahiere ein Archiv in ein bestimmtes Verzeichnis:

`7zr x {{pfad/zu/archiv.7z}} -o{{pfad/zu/ausgabe}}`

- [t]este die Integrität eines Archivs:

`7zr t {{pfad/zu/archiv.7z}}`

- [l]iste die Inhalte eines Archivs auf:

`7zr l {{pfad/zu/archiv.7z}}`

- E[x]trahiere Archivdateien nach `stdout`:

`7zr x {{pfad/zu/archiv.7z}} -so`

- Nutze einen bestimmten Archivtyp:

`7zr a -t{{7z}} {{pfad/zu/archiv.7z}} {{pfad/zu/datei_oder_verzeichnis}}`

- [u]pdate: aktualisiere Dateien in einem bestehenden Archiv:

`7zr u {{pfad/zu/archiv.7z}} {{pfad/zu/datei}}`
