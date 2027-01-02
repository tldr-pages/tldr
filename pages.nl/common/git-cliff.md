# git cliff

> Een zeer aanpasbare changelog-generator.
> Meer informatie: <https://git-cliff.org/docs/usage/args/>.

- Genereer een changelog van alle commits in een Git-repository en sla deze op in `CHANGELOG.md`:

`git cliff >{{CHANGELOG.md}}`

- Genereer een changelog van commits vanaf de laatste tag en toon deze op `stdout`:

`git cliff {{[-l|--latest]}}`

- Genereer een changelog van commits die bij de huidige tag horen (gebruik hiervoor eerst `git checkout` op een tag):

`git cliff --current`

- Genereer een changelog van commits die niet bij een tag horen:

`git cliff {{[-u|--unreleased]}}`

- Schrijf het standaardconfiguratiebestand naar `cliff.toml` in de huidige map:

`git cliff {{[-i|--init]}}`
