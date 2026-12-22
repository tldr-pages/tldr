# npm prune

> Verwijder overbodige pakketten uit `node_modules`.
> Opmerking: overbodige pakketten zijn pakketten in de map node_modules die niet in de afhankelijkhedenlijst van een pakket staan.
> Meer informatie: <https://docs.npmjs.com/cli/npm-prune/>.

- Verwijder alle overbodige pakketten die niet in de afhankelijkheden staan:

`npm prune`

- Verwijder overbodige pakketten en devDependencies (handig voor productiebuilds):

`npm prune --production`

- Simuleer het opschonen en toon wat er zou worden verwijderd zonder wijzigingen aan te brengen:

`npm prune --dry-run`

- Toon de wijzigingen als JSON:

`npm prune --json`

- Verwijder specifieke pakketten op naam:

`npm prune {{pakketnaam}}`
