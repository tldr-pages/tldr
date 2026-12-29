# tokei

> Zeigt Statistiken über Quellcode an.
> Weitere Informationen: <https://github.com/XAMPPRocky/tokei#options>.

- Zeige einen Bericht für den Code in einem Verzeichnis und allen Unterverzeichnissen an:

`tokei {{pfad/zu/verzeichnis}}`

- Zeige einen Bericht für ein Verzeichnis ohne `.min.js`-Dateien an:

`tokei {{pfad/zu/verzeichnis}} {{[-e|--exclude]}} {{*.min.js}}`

- Zeige Statistiken für einzelne Dateien in einem Verzeichnis an:

`tokei {{pfad/zu/verzeichnis}} {{[-f|--files]}}`

- Zeige einen Bericht für alle Dateien vom Typ Rust und Markdown an:

`tokei {{pfad/zu/verzeichnis}} {{[-t|--types]}} {{Rust}},{{Markdown}}`
