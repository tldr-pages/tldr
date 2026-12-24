# conda list

> Toon geïnstalleerde pakketten in een conda-omgeving.
> Meer informatie: <https://docs.conda.io/projects/conda/en/stable/commands/list.html>.

- Toon alle pakketten in de huidige omgeving:

`conda list`

- Toon pakketten in de opgegeven omgeving:

`conda list {{[-n|--name]}} {{omgeving}}`

- Toon pakketten die in een opgegeven pad zijn geïnstalleerd:

`conda list {{[-p|--prefix]}} {{pad/naar/omgeving}}`

- Filter geïnstalleerde pakketten met een `regex`:

`conda list {{regex}}`

- Sla pakketten op voor later gebruik:

`conda list {{[-e|--export]}} >{{pad/naar/pakketlijst.txt}}`
