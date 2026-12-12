# hub issue

> Beheer GitHub-issues.
> Meer informatie: <https://hub.github.com/hub-issue.1.html>.

- Toon de laatste 10 issues met het label `bug`:

`hub issue list {{[-L|--limit]}} 10 {{[-l|--labels]}} "bug"`

- Toon een specifiek issue:

`hub issue show {{issue_nummer}}`

- Toon 10 gesloten issues die aan een specifieke gebruiker zijn toegewezen:

`hub issue {{[-s|--state]}} closed {{[-a|--assignee]}} {{gebruikersnaam}} {{[-L|--limit]}} 10`
