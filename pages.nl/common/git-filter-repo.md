# git filter-repo

> Een veelzijdig hulpmiddel om de Git-geschiedenis te herschrijven.
> Zie ook: `bfg`.
> Meer informatie: <https://github.com/newren/git-filter-repo>.

- Vervang een gevoelige string in alle bestanden:

`git filter-repo --replace-text <(echo '{{zoektekst}}==>{{vervanging}}')`

- Haal één map eruit en behoud de geschiedenis:

`git filter-repo --path {{pad/naar/map}}`

- Verwijder één map en behoud de geschiedenis:

`git filter-repo --path {{pad/naar/map}} --invert-paths`

- Verplaats alles uit een submap één niveau omhoog:

`git filter-repo --path-rename {{pad/naar/map}}/:`
