# gh issue create

> Maak GitHub-issues aan in een repository.
> Meer informatie: <https://cli.github.com/manual/gh_issue_create>.

- Maak interactief een nieuw issue aan in de huidige repository:

`gh issue {{[new|create]}}`

- Maak interactief een nieuw issue aan met het label `bug`:

`gh issue {{[new|create]}} {{[-l|--label]}} "bug"`

- Maak interactief een nieuw issue aan en wijs het toe aan de opgegeven gebruikers:

`gh issue {{[new|create]}} {{[-a|--assignee]}} {{user1,user2,...}}`

- Maak een nieuw issue aan met een titel en inhoud en wijs het toe aan de huidige gebruiker:

`gh issue {{[new|create]}} {{[-t|--title]}} "{{titel}}" {{[-b|--body]}} "{{inhoud}}" {{[-a|--assignee]}} "@me"`

- Maak interactief een nieuw issue aan en lees de inhoud uit een bestand:

`gh issue {{[new|create]}} {{[-F|--body-file]}} {{pad/naar/bestand}}`

- Maak een nieuw issue aan in de standaardwebbrowser:

`gh issue {{[new|create]}} {{[-w|--web]}}`

- Toon de help:

`gh issue {{[new|create]}} {{[-h|--help]}}`
