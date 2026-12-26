# jj diff

> Vergelijk bestandsinhoud tussen twee revisies.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-diff>.

- Toon de wijzigingen van de huidige revisie:

`jj diff`

- Toon de wijzigingen van de opgegeven revsets (bijv. `B::D`, `A..D`, `B|C|D`, enz.):

`jj diff {{[-r|--revisions]}} {{revsets}}`

- Toon de wijzigingen van de ene opgegeven revisie tot de andere:

`jj diff {{[-f|--from]}} {{van_revset}} {{[-t|--to]}} {{naar_revset}}`

- Toon diff-statistieken:

`jj diff --stat`

- Toon een diff in Git-formaat:

`jj diff --git`
