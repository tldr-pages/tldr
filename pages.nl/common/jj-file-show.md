# jj file show

> Toon de inhoud van bestanden in een revisie van een `jj`-repository.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-file-show>.

- Toon de inhoud van een bestand in de werkkopie:

`jj file show {{pad/naar/bestand}}`

- Toon de inhoud van een bestand in een specifieke revisie:

`jj file show {{[-r|--revision]}} {{revisie}} {{pad/naar/bestand}}`

- Toon de inhoud van alle bestanden in een map recursief:

`jj file show {{pad/naar/map}}`

- Toon bestandsmetadata met een aangepaste sjabloon:

`jj file show {{[-T|--template]}} "{{sjabloon}}" {{pad/naar/bestand}}`
