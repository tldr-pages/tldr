# jj file chmod

> Stel de uitvoerbaar-bit in of verwijder deze voor paden in een `jj`-repository.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-file-chmod>.

- Maak een bestand uitvoerbaar in de werkkopie:

`jj file chmod {{[x|executable]}} {{pad/naar/bestand}}`

- Maak een bestand niet-uitvoerbaar (normaal) in de werkkopie:

`jj file chmod {{[n|normal]}} {{pad/naar/bestand}}`

- Maak meerdere bestanden uitvoerbaar:

`jj file chmod {{[x|executable]}} {{pad/naar/bestand1 pad/naar/bestand2 ...}}`

- Maak een bestand uitvoerbaar in een specifieke revisie:

`jj file chmod {{[-r|--revision]}} {{revisie}} {{[x|executable]}} {{pad/naar/bestand}}`
