# git show-index

> Toon de ingepakte archiefindex van een Git-repository.
> Meer informatie: <https://git-scm.com/docs/git-show-index>.

- Lees een IDX-bestand van een Git-packfile en toon de inhoud op `stdout`:

`git show-index {{pad/naar/bestand.idx}}`

- Geef het hash-algoritme voor het indexbestand op (experimenteel):

`git show-index --object-format {{sha1|sha256}} {{pad/naar/bestand}}`
