# npm repo

> Open de repositorypagina van een pakket in de browser.
> Meer informatie: <https://docs.npmjs.com/cli/npm-repo/>.

- Open de repositorypagina van het huidige project (op basis van `package.json`):

`npm repo`

- Open de repositorypagina van een specifiek pakket uit de registry:

`npm repo {{pakketnaam}}`

- Open repositorypagina's van meerdere pakketten:

`npm repo {{pakketnaam1 pakketnaam2 ...}}`

- Toon de repository-URL in plaats van deze in de browser te openen:

`npm repo --browser false`

- Open de repositorypagina van een pakket in een specifieke browser:

`npm repo --browser {{browsernaam}}`

- Open de repositorypagina van een pakket in een specifieke werkruimte:

`npm repo --workspace {{werkruimtenaam}}`
