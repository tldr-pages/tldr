# gh issue

> Beheer GitHub-issues.
> Meer informatie: <https://cli.github.com/manual/gh_issue>.

- Toon een specifiek issue:

`gh issue view {{issue_nummer}}`

- Toon een specifiek issue in de standaardwebbrowser:

`gh issue view {{issue_nummer}} {{[-w|--web]}}`

- Maak een nieuw issue aan in de standaardwebbrowser:

`gh issue {{[new|create]}} {{[-w|--web]}}`

- Toon de laatste 10 issues met het label `bug`:

`gh issue {{[ls|list]}} {{[-L|--limit]}} 10 {{[-l|--label]}} "bug"`

- Toon gesloten issues van een specifieke gebruiker:

`gh issue {{[ls|list]}} {{[-s|--state]}} closed {{[-A|--author]}} {{gebruikersnaam}}`

- Toon de status van de voor de gebruiker relevante issues in een specifieke repository:

`gh issue status {{[-R|--repo]}} {{eigenaar}}/{{repository}}`

- Heropen een specifiek issue:

`gh issue reopen {{issue_nummer}}`
