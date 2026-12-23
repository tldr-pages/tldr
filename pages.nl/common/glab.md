# glab

> Werk naadloos met GitLab.
> Sommige subcommando's, zoals `repo`, hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://gitlab.com/gitlab-org/cli/-/tree/main/docs/source>.

- Kloon een GitLab-repository lokaal:

`glab repo clone {{eigenaar}}/{{repository}}`

- Maak een nieuwe issue aan:

`glab issue create`

- Bekijk en filter de open issues van de huidige repository:

`glab issue list`

- Bekijk een issue in de standaardbrowser:

`glab issue view {{[-w|--web]}} {{issuenummer}}`

- Maak een merge request aan:

`glab mr create`

- Bekijk een pull request in de standaardwebbrowser:

`glab mr view {{[-w|--web]}} {{pr_nummer}}`

- Check een specifieke pull request lokaal uit:

`glab {{[co|mr checkout]}} {{pr_nummer}}`
