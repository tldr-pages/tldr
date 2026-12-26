# conda search

> Zoek naar pakketten en toon hun details.
> Meer informatie: <https://docs.conda.io/projects/conda/en/latest/commands/search.html>.

- Zoek naar een specifiek pakket:

`conda search {{pakketnaam}}`

- Zoek naar een pakket samen met de details:

`conda search {{pakketnaam}} {{[-i|--info]}}`

- Zoek naar pakketten met `string` in de pakketnaam:

`conda search "*string*"`

- Zoek naar een specifieke versie van het pakket:

`conda search "{{pakketnaam}}>={{pakketversie}}"`

- Zoek een pakket binnen een specifiek kanaal:

`conda search {{kanaal}}::{{pakketnaam}}`

- Zoek of het pakket in een lokale omgeving is geïnstalleerd:

`conda search --envs {{pakketnaam}}`
