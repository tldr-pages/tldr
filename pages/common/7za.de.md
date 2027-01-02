# 7za

> Dateiarchivierer mit hoher Kompressionsrate.
> Ähnlich wie `7z`, unterstützt aber weniger Dateitypen und ist plattformübergreifend.
> Weitere Informationen: <https://manned.org/7za>.

- [a]rchiviere eine Datei oder ein Verzeichnis:

`7za a {{pfad/zu/archiv.7z}} {{pfad/zu/datei_oder_verzeichnis}}`

- Verschlüssele ein bestehendes Archiv (einschließlich der Dateinamen):

`7za a {{pfad/zu/verschlusselt.7z}} -p{{passwort}} -mhe={{on}} {{pfad/zu/archiv.7z}}`

- E[x]trahiere ein Archiv und behalte die originale Verzeichnisstruktur bei:

`7za x {{pfad/zu/archiv.7z}}`

- E[x]trahiere ein Archiv in ein bestimmtes Verzeichnis:

`7za x {{pfad/zu/archiv.7z}} -o{{pfad/zu/ausgabe}}`

- E[x]trahiere ein Archiv nach `stdout`:

`7za x {{pfad/zu/archiv.7z}} -so`

- [a]rchiviere mit einem bestimmten Archivtyp:

`7za a -t{{7z|bzip2|gzip|lzip|tar|...}} {{pfad/zu/archiv.7z}} {{pfad/zu/datei_oder_verzeichnis}}`

- [l]iste die Inhalte eines Archivs auf:

`7za l {{pfad/zu/archiv.7z}}`

- Lege die Kompressionsstufe fest (höher bedeutet stärkere Kompression, aber geringere Geschwindigkeit):

`7za a {{pfad/zu/archiv.7z}} -mx={{0|1|3|5|7|9}} {{pfad/zu/datei_oder_verzeichnis}}`
