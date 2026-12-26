# jj file

> Beheer en inspecteer bestanden in een `jj`-repository.
> Sommige subcommando's, zoals `annotate`, `show`, `track`, `untrack`, enz., hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-file>.

- Toon de bestanden die in de werkkopie worden gevolgd:

`jj file list`

- Toon de inhoud van een bestand in de werkkopie:

`jj file show {{pad/naar/bestand}}`

- Toon de inhoud van een bestand uit een andere revisie:

`jj file show {{[-r|--revision]}} {{revset}} {{pad/naar/bestand}}`

- Zoek naar een patroon in gevolgde bestanden:

`jj file search {{[-p|--pattern]}} "{{patroon}}"`

- Toon de bronwijziging van een bestand regel voor regel:

`jj file annotate {{pad/naar/bestand}}`

- Volg opgegeven paden in de werkkopie:

`jj file track {{pad/naar/bestand_of_map}}`

- Stop met het volgen van opgegeven paden in de werkkopie:

`jj file untrack {{pad/naar/bestand_of_map}}`

- Stel de uitvoerbaar-bit van een bestand in of verwijder deze:

`jj file chmod {{[-x|--executable]}} {{pad/naar/bestand}}`
