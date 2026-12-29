# eza

> Moderner, gepflegter Ersatz für `ls`, basierend auf `exa`.
> Weitere Informationen: <https://github.com/eza-community/eza>.

- Liste Dateien einzeln pro Zeile auf:

`eza {{[-1|--oneline]}}`

- Liste alle Dateien einschließlich versteckter Dateien auf:

`eza {{[-a|--all]}}`

- Liste alle Dateien im Langformat auf (Berechtigungen, Eigentümer, Größe und Änderungsdatum):

`eza {{[-al|--all --long]}}`

- Liste Dateien sortiert mit den größten zuerst auf:

`eza {{[-r|--reverse]}} {{[-s|--sort]}} {{size}}`

- Zeige einen Verzeichnisbaum bis zu drei Ebenen tief an:

`eza {{[-lT|--long --tree]}} {{[-L|--level]}} 3`

- Liste Dateien sortiert nach Änderungsdatum auf (älteste zuerst):

`eza {{[-l|--long]}} {{[-s|--sort]}} {{modified}}`

- Liste Dateien mit Kopfzeilen, Symbolen und Git-Status auf:

`eza {{[-lh|--long --header]}} --icons --git`

- Liste keine Dateien auf, die in `.gitignore` genannt sind:

`eza --git-ignore`
