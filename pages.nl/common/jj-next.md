# jj next

> Verplaats de werkkopie-commit naar een onderliggende revisie.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-next>.

- Verplaats de werkkopie-commit naar de volgende onderliggende revisie:

`jj next`

- Verplaats de werkkopie-commit een aantal revisies vooruit:

`jj next {{offset}}`

- Bewerk de onderliggende revisie direct, in plaats van een nieuwe werkkopie-commit aan te maken:

`jj next {{[-e|--edit]}}`

- Maak een nieuwe werkkopie-commit aan in plaats van de onderliggende revisie direct te bewerken:

`jj next {{[-n|--no-edit]}}`

- Spring naar de volgende onderliggende revisie met conflicten:

`jj next --conflict`
