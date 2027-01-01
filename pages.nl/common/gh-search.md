# gh search

> Zoek in heel GitHub.
> Meer informatie: <https://cli.github.com/manual/gh_search>.

- Zoek naar code die specifieke trefwoorden bevat:

`gh search code {{trefwoord1 trefwoord2 ...}}`

- Zoek naar issues met een specifieke zin:

`gh search issues "{{zoekzin}}"`

- Zoek commits van een specifieke auteur:

`gh search commits --author {{gebruikersnaam}}`

- Zoek pull requests die aan jezelf zijn toegewezen en nog open zijn:

`gh search prs --assignee @me --state open`

- Zoek repositories in een organisatie op onderwerp:

`gh search repos --owner {{organisatie_naam}} --topic {{topic_naam}}`

- Zoek issues zonder een bepaald label (Unix-achtige systemen):

`gh search issues -- "{{zoekopdracht}} -label:{{label_naam}}"`

- Zoek issues zonder een bepaald label (PowerShell):

`gh --% search issues -- "{{zoekopdracht}} -label:{{label_naam}}"`

- Open de zoekopdracht in de webbrowser:

`gh search {{subcommando}} {{[-w|--web]}} {{query}}`
