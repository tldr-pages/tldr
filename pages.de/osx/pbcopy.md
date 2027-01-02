# pbcopy

> Kopiere Daten aus `stdin` in die Zwischenablage.
> Vergleichbar mit dem Tastenkürzel `<Cmd c>`.
> Weitere Informationen: <https://keith.github.io/xcode-man-pages/pbcopy.1.html>.

- Kopiere den Inhalt einer bestimmten Datei in die Zwischenablage:

`pbcopy <{{pfad/zu/datei}}`

- Kopiere die Ausgabe eines bestimmten Befehls in die Zwischenablage:

`find . -type f -name "*.png" | pbcopy`
