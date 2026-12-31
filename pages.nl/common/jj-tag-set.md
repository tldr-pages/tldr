# jj tag set

> Maak tags aan of werk ze bij in een `jj`-repository.
> Zie ook: `jj tag delete`, `jj tag list`.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-tag-set>.

- Maak een tag aan die naar de revisie van de huidige werkkopie wijst:

`jj tag {{[s|set]}} {{tag_naam}}`

- Maak een tag aan die naar een specifieke revisie wijst:

`jj tag {{[s|set]}} {{tag_naam}} {{[-r|--revision]}} {{revisie}}`

- Maak meerdere tags aan die naar dezelfde revisie wijzen:

`jj tag {{[s|set]}} {{tag1 tag2 ...}} {{[-r|--revision]}} {{revisie}}`

- Verplaats een bestaande tag naar een andere revisie:

`jj tag {{[s|set]}} {{tag_naam}} {{[-r|--revision]}} {{revisie}} --allow-move`

- Maak een tag aan die naar de bovenliggende revisie van de huidige revisie wijst:

`jj tag {{[s|set]}} {{tag_naam}} {{[-r|--revision]}} @-`
