# jj squash

> Verplaats wijzigingen van een revisie naar een andere revisie.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-squash>.

- Verplaats alle wijzigingen van de huidige revisie naar de bovenliggende revisie:

`jj squash`

- Verplaats alle wijzigingen van de opgegeven revisie naar de bovenliggende revisie:

`jj squash {{[-r|--revision]}} {{revset}}`

- Verplaats alle wijzigingen van de opgegeven revisie(s) naar een andere opgegeven revisie:

`jj squash {{[-f|--from]}} {{revsets}} {{[-t|--into]}} {{revset}}`

- Kies interactief welke delen worden gesquasht:

`jj squash {{[-i|--interactive]}}`
