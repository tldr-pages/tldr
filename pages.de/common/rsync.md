# rsync

> Übertrage Dateien zu oder von einem entfernten Host (aber nicht zwischen zwei entfernten Hosts), standardmäßig über SSH.
> Um einen entfernten Pfad anzugeben, verwende `benutzer@host:pfad/zu/datei_oder_verzeichnis`.
> Weitere Informationen: <https://download.samba.org/pub/rsync/rsync.1>.

- Übertrage eine Datei (verwende `--dry-run`, um die Übertragung zu simulieren):

`rsync {{pfad/zu/quelle}} {{pfad/zu/ziel}}`

- Verwende den Archivmodus (kopiere Verzeichnisse rekursiv, kopiere symbolische Links, ohne sie aufzulösen, und behalte Berechtigungen, Besitz und Änderungszeiten bei):

`rsync {{[-a|--archive]}} {{pfad/zu/quelle}} {{pfad/zu/ziel}}`

- Komprimiere die Daten während der Übertragung, zeige den Fortschritt ausführlich und in menschenlesbarer Form an und behalte bei einem Abbruch teilweise übertragene Dateien:

`rsync {{[-zvhP|--compress --verbose --human-readable --partial --progress]}} {{pfad/zu/quelle}} {{pfad/zu/ziel}}`

- Kopiere Verzeichnisse rekursiv und stelle sicher, dass jede Datei vollständig auf den Datenträger geschrieben wird, statt im RAM zu verbleiben:

`rsync {{[-r|--recursive]}} --fsync {{pfad/zu/quelle}} {{pfad/zu/ziel}}`

- Übertrage den Inhalt eines Verzeichnisses, aber nicht das Verzeichnis selbst:

`rsync {{[-r|--recursive]}} {{pfad/zu/quelle}}/ {{pfad/zu/ziel}}`

- Verwende den Archivmodus, löse symbolische Links auf und überspringe Dateien, die am Ziel neuer sind:

`rsync {{[-auL|--archive --update --copy-links]}} {{pfad/zu/quelle}} {{pfad/zu/ziel}}`

- Übertrage ein Verzeichnis von einem entfernten Host, auf dem `rsyncd` läuft, und lösche Dateien am Ziel, die in der Quelle nicht existieren:

`rsync {{[-r|--recursive]}} --delete rsync://{{host}}/{{pfad/zu/quelle}} {{pfad/zu/ziel}}`

- Übertrage eine Datei über SSH mit einem anderen Port als dem Standardport (22) und zeige den Gesamtfortschritt an:

`rsync {{[-e|--rsh]}} 'ssh -p {{port}}' --info progress2 {{host}}:{{pfad/zu/quelle}} {{pfad/zu/ziel}}`
