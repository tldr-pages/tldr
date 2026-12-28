# glab issue

> Beheer GitLab-issues.
> Meer informatie: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/issue/_index.md>.

- Toon een specifieke issue:

`glab issue view {{issuenummer}}`

- Toon een specifieke issue in de standaardwebbrowser:

`glab issue view {{issuenummer}} {{[-w|--web]}}`

- Maak een nieuwe issue aan in de standaardwebbrowser:

`glab issue create --web`

- Toon de laatste 10 issues met het label `bug`:

`glab issue list {{[-P|--per-page]}} 10 {{[-l|--label]}} "bug"`

- Toon gesloten issues van een specifieke gebruiker:

`glab issue list {{[-c|--closed]}} --author {{gebruikersnaam}}`

- Heropen een specifieke issue:

`glab issue reopen {{issuenummer}}`
