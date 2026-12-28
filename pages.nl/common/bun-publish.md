# bun publish

> Publiceer een pakket naar de npm-registry.
> Meer informatie: <https://bun.com/docs/pm/cli/publish>.

- Publiceer het huidige pakket naar de npm-registry:

`bun publish`

- Publiceer een pakket vanuit een specifieke map:

`bun publish {{pad/naar/pakketmap}}`

- Publiceer een scoped pakket met een specifiek toegangsniveau:

`bun publish --access {{public|restricted}}`

- Publiceer een pakket naar een eigen registry:

`bun publish --registry {{registry}}`

- Simuleer wat er gepubliceerd zou worden zonder te uploaden:

`bun publish --dry-run`

- Publiceer een pakket met een specifieke distributietag:

`bun publish --tag {{tagnaam}}`

- Publiceer met een eenmalig wachtwoord voor accounts met 2FA:

`bun publish --otp {{eenmalig_wachtwoord}}`

- Publiceer met een specifiek authenticatietype:

`bun publish --auth-type {{web|legacy}}`
