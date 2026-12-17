# npm cache

> Beheer de npm-pakketcache.
> Meer informatie: <https://docs.npmjs.com/cli/npm-cache/>.

- Voeg een specifiek pakket toe aan de cache:

`npm cache add {{pakketnaam}}`

- Wis een specifiek gecachet item op sleutel:

`npm cache clean {{sleutel}}`

- Wis de volledige npm-cache:

`npm cache clean {{[-f|--force]}}`

- Toon gecachete pakketten:

`npm cache ls`

- Toon gecachete pakketten die overeenkomen met een specifieke naam en versie:

`npm cache ls {{naam}}@{{versie}}`

- Controleer de integriteit van de npm-cache:

`npm cache verify`

- Toon alle items in de npx-cache:

`npm cache npx ls`
