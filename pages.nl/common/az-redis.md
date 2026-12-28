# az redis

> Beheer Redis-caches.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/redis>.

- Maak een nieuwe Redis-cacheinstantie aan:

`az redis create --location {{locatie}} {{[-n|--name]}} {{naam}} {{[-g|--resource-group]}} {{resourcegroep}} --sku {{Basic|Premium|Standard}} --vm-size {{c0|c1|c2|c3|c4|c5|c6|p1|p2|p3|p4|p5}}`

- Werk een Redis-cache bij:

`az redis update {{[-n|--name]}} {{naam}} {{[-g|--resource-group]}} {{resourcegroep}} --sku {{Basic|Premium|Standard}} --vm-size {{c0|c1|c2|c3|c4|c5|c6|p1|p2|p3|p4|p5}}`

- Exporteer gegevens die in een Redis-cache zijn opgeslagen:

`az redis export --container {{container}} --file-format {{bestandsformaat}} {{[-n|--name]}} {{naam}} --prefix {{voorvoegsel}} {{[-g|--resource-group]}} {{resourcegroep}}`

- Verwijder een Redis-cache:

`az redis delete {{[-n|--name]}} {{naam}} {{[-g|--resource-group]}} {{resourcegroep}} {{[-y|--yes]}}`
