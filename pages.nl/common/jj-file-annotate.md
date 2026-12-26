# jj file annotate

> Toon de bronwijziging voor elke regel van een doelbestand in een `jj`-repository.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-file-annotate>.

- Annoteer een bestand regel voor regel in de werkkopie:

`jj file annotate {{pad/naar/bestand}}`

- Annoteer een bestand vanaf een specifieke revisie:

`jj file annotate {{[-r|--revision]}} {{revisie}} {{pad/naar/bestand}}`

- Annoteer een bestand met een aangepaste sjabloon:

`jj file annotate {{[-T|--template]}} "{{sjabloon}}" {{pad/naar/bestand}}`
