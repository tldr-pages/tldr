# jj prev

> Verplaats de werkkopie-commit naar een bovenliggende revisie.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-prev>.

- Verplaats de werkkopie-commit naar de vorige bovenliggende revisie:

`jj prev`

- Verplaats de werkkopie-commit een aantal revisies achteruit:

`jj prev {{offset}}`

- Bewerk de bovenliggende revisie direct, in plaats van een nieuwe werkkopie-commit aan te maken:

`jj prev {{[-e|--edit]}}`

- Maak een nieuwe werkkopie-commit aan in plaats van de bovenliggende revisie direct te bewerken:

`jj prev {{[-n|--no-edit]}}`

- Spring naar de vorige bovenliggende revisie met conflicten:

`jj prev --conflict`
