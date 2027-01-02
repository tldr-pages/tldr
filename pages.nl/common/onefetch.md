# onefetch

> Toon projectinformatie en codestatistieken voor een lokale Git-repository.
> Meer informatie: <https://github.com/o2sh/onefetch/wiki/command-line-options>.

- Toon statistieken voor de Git-repository in de huidige werkmap:

`onefetch`

- Toon statistieken voor de Git-repository in de opgegeven map:

`onefetch {{pad/naar/map}}`

- Negeer commits van bots:

`onefetch --no-bots`

- Negeer samenvoegingscommits:

`onefetch --no-merges`

- Toon de ASCII-art van het taallogo niet:

`onefetch --no-art`

- Toon `n` auteurs, talen of file churns (standaard: 3, 6 en 3):

`onefetch --number-of-{{authors|languages|file-churns}} {{n}}`

- Negeer de opgegeven bestanden en mappen:

`onefetch {{[-e|--exclude]}} {{pad/naar/bestand_of_map|regex}}`

- Detecteer alleen talen uit de opgegeven categorieën (standaard: programmeertalen en opmaaktalen):

`onefetch {{[-T|--type]}} {{programming|markup|prose|data}}`
