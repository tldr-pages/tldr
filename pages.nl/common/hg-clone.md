# hg clone

> Maak een kopie van een bestaande repository in een nieuwe map.
> Meer informatie: <https://www.mercurial-scm.org/help/commands/clone>.

- Kloon een repository naar een opgegeven map:

`hg clone {{externe_repository_bron}} {{pad/naar/bestemming}}`

- Kloon een repository tot de kop van een specifieke branch, zonder latere commits:

`hg clone {{[-b|--branch]}} {{branch}} {{externe_repository_bron}}`

- Kloon een repository met alleen de `.hg`-map, zonder bestanden uit te checken:

`hg clone {{[-U|--noupdate]}} {{externe_repository_bron}}`

- Kloon een repository naar een specifieke revisie, tag of branch en behoud de volledige geschiedenis:

`hg clone {{[-u|--updaterev]}} {{revisie}} {{externe_repository_bron}}`

- Kloon een repository tot een specifieke revisie zonder nieuwere geschiedenis:

`hg clone {{[-r|--rev]}} {{revisie}} {{externe_repository_bron}}`
