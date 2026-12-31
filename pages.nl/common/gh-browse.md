# gh browse

> Open een GitHub-repository in de browser of toon de URL.
> Meer informatie: <https://cli.github.com/manual/gh_browse>.

- Open de homepage van de huidige repository in de standaardwebbrowser:

`gh browse`

- Open de homepage van een specifieke repository in de standaardwebbrowser:

`gh browse {{eigenaar}}/{{repository}}`

- Open de instellingenpagina van de huidige repository in de standaardwebbrowser:

`gh browse {{[-s|--settings]}}`

- Open de wiki van de huidige repository in de standaardwebbrowser:

`gh browse {{[-w|--wiki]}}`

- Open een specifiek issue of een specifieke pull request in de webbrowser:

`gh browse {{issue_number|pull_request_number}}`

- Open een specifieke branch in de webbrowser:

`gh browse {{[-b|--branch]}} {{branch_naam}}`

- Open een specifiek bestand of een specifieke map van de huidige repository in de webbrowser:

`gh browse {{pad/naar/bestand_of_map}}`

- Toon de doel-URL zonder de webbrowser te openen:

`gh browse {{[-n|--no-browser]}}`
