# gh repo

> Werk met GitHub-repositories.
> Meer informatie: <https://cli.github.com/manual/gh_repo>.

- Maak interactief een nieuwe repository aan:

`gh repo {{[new|create]}}`

- Kloon een repository:

`gh repo clone {{eigenaar}}/{{repository}}`

- Fork en kloon een repository:

`gh repo fork {{eigenaar}}/{{repository}} --clone`

- Bekijk een repository in de standaardwebbrowser:

`gh repo view {{repository}} {{[-w|--web]}}`

- Toon repositories van een specifieke gebruiker of organisatie (als de eigenaar niet is ingesteld, is de standaardeigenaar de ingelogde gebruiker):

`gh repo {{[ls|list]}} {{eigenaar}}`

- Toon alleen repositories die geen forks zijn en beperk het aantal te tonen repositories (standaard: 30):

`gh repo {{[ls|list]}} {{eigenaar}} --source {{[-L|--limit]}} {{limiet}}`

- Toon repositories met een specifieke primaire programmeertaal:

`gh repo {{[ls|list]}} {{eigenaar}} {{[-l|--language]}} {{taalnaam}}`

- Synchroniseer de huidige lokale repository met de upstream:

`gh repo sync`
