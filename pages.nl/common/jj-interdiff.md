# jj interdiff

> Vergelijk de wijzigingen van twee revisies.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-interdiff>.

- Vergelijk de wijzigingen van een revisie met de werkkopie:

`jj interdiff {{[-f|--from]}} {{revset}}`

- Vergelijk de wijzigingen van een revisie met een andere revisie:

`jj interdiff {{[-f|--from]}} {{van_revset}} {{[-t|--to]}} {{naar_revset}}`

- Vergelijk alleen de wijzigingen in specifieke paden:

`jj interdiff {{[-f|--from]}} {{van_revset}} {{[-t|--to]}} {{naar_revset}} {{filesets}}`

- Toon een samenvatting van de wijzigingen:

`jj interdiff {{[-f|--from]}} {{revset}} {{[-s|--summary]}}`

- Toon diff-statistieken:

`jj interdiff {{[-f|--from]}} {{revset}} --stat`

- Toon een diff in Git-formaat:

`jj interdiff {{[-f|--from]}} {{revset}} --git`

- Toon een diff op woordniveau waarbij wijzigingen alleen met kleur worden aangegeven:

`jj interdiff {{[-f|--from]}} {{revset}} --color-words`
