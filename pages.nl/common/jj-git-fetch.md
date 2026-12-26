# jj git fetch

> Haal gegevens op van een Git-remote en download objecten en refs uit de externe repository.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-git-fetch>.

- Haal de laatste wijzigingen op van de standaard externe repository:

`jj git fetch`

- Haal de laatste wijzigingen op van een opgegeven externe repository:

`jj git fetch --remote {{remote}}`

- Haal de laatste wijzigingen alleen op van opgegeven branches:

`jj git fetch {{[-b|--branch]}} {{branch}}`

- Haal de laatste wijzigingen op van alle remotes:

`jj git fetch --all-remotes`
