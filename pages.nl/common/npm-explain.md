# npm explain

> Leg uit hoe een pakket is geïnstalleerd, met zijn afhankelijkheden en de redenen voor opname.
> Meer informatie: <https://docs.npmjs.com/cli/explain/>.

- Leg uit waarom een specifiek pakket is geïnstalleerd:

`npm {{[why|explain]}} {{pakketnaam}}`

- Toon de uitleg in JSON-formaat:

`npm {{[why|explain]}} {{pakketnaam}} --json`

- Neem peer-afhankelijkheden op in de uitleg:

`npm {{[why|explain]}} {{pakketnaam}} --include peer`

- Beperk de diepte van de uitleg tot 2 niveaus:

`npm {{[why|explain]}} {{pakketnaam}} --depth 2`
