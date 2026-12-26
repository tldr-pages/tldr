# npm publish

> Publiceer een pakket naar de npm-registry.
> Meer informatie: <https://docs.npmjs.com/cli/publish/>.

- Publiceer het huidige pakket naar de standaard npm-registry:

`npm publish`

- Publiceer een pakket vanuit een specifieke map:

`npm publish {{pad/naar/pakketmap}}`

- Publiceer een pakket met scope met openbare toegang:

`npm publish --access public`

- Publiceer een pakket met scope met beperkte (privé) toegang:

`npm publish --access restricted`

- Publiceer een pakket naar een aangepaste registry:

`npm publish --registry {{https://registry.npmjs.org/}}`

- Simuleer wat er zou worden gepubliceerd zonder te uploaden:

`npm publish --dry-run`

- Publiceer een pakket met een specifieke distributietag (bijv. beta):

`npm publish --tag {{beta}}`

- Publiceer met een eenmalig wachtwoord voor accounts met 2FA:

`npm publish --otp {{eenmalig_wachtwoord}}`
