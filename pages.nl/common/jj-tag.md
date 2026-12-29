# jj tag

> Beheer tags in een `jj`-repository.
> Sommige subcommando's, zoals `delete`, `list` en `set`, hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-tag>.

- Maak een tag aan die naar de revisie van de huidige werkkopie wijst:

`jj tag {{[s|set]}} {{tag_naam}}`

- Maak een tag aan die naar een specifieke revisie wijst:

`jj tag {{[s|set]}} {{tag_naam}} {{[-r|--revision]}} {{revisie}}`

- Toon alle tags:

`jj tag {{[l|list]}}`

- Toon tags die overeenkomen met een patroon, gesorteerd op committerdatum (nieuwste eerst):

`jj tag {{[l|list]}} --sort committer-date- "{{patroon}}"`

- Verplaats een bestaande tag naar een andere revisie:

`jj tag {{[s|set]}} {{tag_naam}} {{[-r|--revision]}} {{revisie}} --allow-move`

- Verwijder een tag:

`jj tag {{[d|delete]}} {{tag_naam}}`

- Verwijder tags die overeenkomen met een `glob`-patroon:

`jj tag {{[d|delete]}} "{{glob:v1.*}}"`

- Toon de help:

`jj tag {{[-h|--help]}}`
