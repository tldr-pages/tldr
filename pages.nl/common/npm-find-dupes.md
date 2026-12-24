# npm find-dupes

> Identificeer dubbele afhankelijkheden in `node_modules`.
> Meer informatie: <https://docs.npmjs.com/cli/npm-find-dupes/>.

- Toon alle dubbele pakketten in `node_modules`:

`npm find-dupes`

- Neem `devDependencies` mee bij het opsporen van duplicaten:

`npm find-dupes --include dev`

- Toon alle dubbele exemplaren van een specifiek pakket in `node_modules`:

`npm find-dupes {{pakketnaam}}`

- Sluit optionele afhankelijkheden uit van het opsporen van duplicaten:

`npm find-dupes --omit optional`

- Stel het logniveau voor de uitvoer in:

`npm find-dupes --loglevel {{silent|error|warn|info|verbose}}`

- Toon informatie over duplicaten in JSON-formaat:

`npm find-dupes --json`

- Beperk het zoeken naar duplicaten tot specifieke scopes:

`npm find-dupes --scope {{@scope1,@scope2}}`

- Sluit specifieke scopes uit van het opsporen van duplicaten:

`npm find-dupes --omit-scope {{@scope1,@scope2}}`
