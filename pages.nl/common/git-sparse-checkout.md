# git sparse-checkout

> Check slechts een deel van de bestanden van een repository uit in plaats van alles te klonen of uit te checken.
> Meer informatie: <https://manned.org/git-sparse-checkout>.

- Schakel sparse checkout in:

`git sparse-checkout init`

- Schakel sparse checkout uit en herstel de volledige repository:

`git sparse-checkout disable`

- Geef op welke mappen (of bestanden) moeten worden opgenomen:

`git sparse-checkout set {{pad/naar/map}}`

- Voeg later meer paden toe:

`git sparse-checkout add {{pad/naar/map}}`
