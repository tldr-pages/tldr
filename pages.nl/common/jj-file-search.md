# jj file search

> Zoek naar inhoud in bestanden in een `jj`-repository.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-file-search>.

- Zoek naar bestanden met regels die overeenkomen met een `regex` in de werkkopie:

`jj file search {{[-p|--pattern]}} "{{regex}}"`

- Zoek naar bestanden met regels die overeenkomen met een `glob`-patroon in de werkkopie:

`jj file search {{[-p|--pattern]}} "{{glob:*pattern*}}"`

- Zoek naar inhoud in bestanden in een specifieke revisie:

`jj file search {{[-r|--revision]}} {{revisie}} {{[-p|--pattern]}} "{{patroon}}"`

- Zoek alleen binnen specifieke paden of bestanden:

`jj file search {{[-p|--pattern]}} "{{patroon}}" {{pad/naar/bestand_of_map}}`
