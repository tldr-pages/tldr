# gh gist

> Werk met GitHub Gists.
> Meer informatie: <https://cli.github.com/manual/gh_gist>.

- Maak een nieuwe Gist aan van een of meer bestanden:

`gh gist {{[new|create]}} {{pad/naar/bestand1 pad/naar/bestand2 ...}}`

- Maak een nieuwe Gist aan met een specifieke [desc]ription:

`gh gist {{[new|create]}} {{pad/naar/bestand1 pad/naar/bestand2 ...}} {{[-d|--desc]}} "{{beschrijving}}"`

- Bewerk een Gist:

`gh gist edit {{id|url}}`

- Toon maximaal 42 Gists van de ingelogde gebruiker:

`gh gist {{[ls|list]}} {{[-L|--limit]}} 42`

- Bekijk een Gist in de standaardbrowser zonder Markdown te renderen:

`gh gist view {{id|url}} {{[-w|--web]}} {{[-r|--raw]}}`
