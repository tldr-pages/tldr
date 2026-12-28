# glab snippet

> Maak GitLab-snippets aan.
> Meer informatie: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/snippet/_index.md>.

- Maak een nieuwe projectsnippet aan vanuit een bestand:

`glab snippet create {{pad/naar/bestand}} {{[-t|--title]}} "{{titel}}"`

- Maak een nieuwe persoonlijke snippet aan:

`glab snippet create {{[-p|--personal]}} {{pad/naar/bestand}} {{[-t|--title]}} "{{titel}}"`

- Maak een snippet aan met een beschrijving:

`glab snippet create {{pad/naar/bestand}} {{[-t|--title]}} "{{titel}}" {{[-d|--description]}} "{{beschrijving}}"`

- Maak een snippet aan met een specifiek zichtbaarheidsniveau:

`glab snippet create {{pad/naar/bestand}} {{[-t|--title]}} "{{titel}}" {{[-v|--visibility]}} {{public|internal|private}}`

- Maak een snippet aan vanuit `stdin`:

`echo "{{code}}" | glab snippet create {{[-t|--title]}} "{{titel}}" {{[-f|--filename]}} "{{bestandsnaam}}"`

- Maak een snippet aan voor een specifieke repository:

`glab snippet create {{[-R|--repo]}} {{eigenaar}}/{{repository}} {{pad/naar/bestand}} {{[-t|--title]}} "{{titel}}"`
