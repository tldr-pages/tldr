# jj restore

> Herstel bestanden uit een andere revisie.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-restore>.

- Herstel bestanden uit een revisie naar een andere revisie:

`jj restore {{[-f|--from]}} {{revset}} {{[-t|--into]}} {{revset}} {{filesets}}`

- Maak de wijzigingen in een revisie ongedaan ten opzichte van de samenvoeging van de bovenliggende revisies:

`jj restore {{[-c|--changes-in]}} {{revset}} {{filesets}}`

- Kies interactief welke delen worden hersteld:

`jj restore {{[-f|--from]}} {{revset}} {{[-t|--into]}} {{revset}} {{[-i|--interactive]}}`
