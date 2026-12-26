# conda notices

> Haal de nieuwste kanaalmeldingen op.
> Meer informatie: <https://docs.conda.io/projects/conda/en/latest/commands/notices.html>.

- Toon meldingen voor het standaardkanaal en alle `.condarc`-kanalen:

`conda notices`

- Neem een specifiek kanaal mee:

`conda notices {{[-c|--channel]}} {{kanaalnaam}}`

- Negeer standaard- en `.condarc`-kanalen:

`conda notices {{[-c|--channel]}} {{kanaalnaam}} --override-channels`
