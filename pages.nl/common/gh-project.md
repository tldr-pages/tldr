# gh project

> Werk met GitHub Projects.
> Meer informatie: <https://cli.github.com/manual/gh_project>.

- Toon projecten van de momenteel geauthenticeerde gebruiker:

`gh project {{[ls|list]}}`

- Toon projecten van een specifieke gebruiker of organisatie:

`gh project {{[ls|list]}} --owner {{eigenaar}}`

- Bekijk een project op nummer:

`gh project view {{projectnummer}} --owner {{eigenaar}}`

- Maak een nieuw project aan:

`gh project create --owner {{eigenaar}} --title {{projecttitel}}`

- Voeg een item (issue of pull request) toe aan een project:

`gh project item-add {{projectnummer}} --owner {{eigenaar}} --url {{issue_of_pr_url}}`

- Toon items in een project:

`gh project item-list {{projectnummer}} --owner {{eigenaar}}`

- Sluit een project:

`gh project close {{projectnummer}} --owner {{eigenaar}}`
