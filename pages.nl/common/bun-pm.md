# bun pm

> Een set hulpmiddelen voor het werken met de pakketbeheerder van Bun.
> Sommige subcommando's zoals `pack`, `pkg`, enz. hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://bun.com/docs/pm/cli/pm>.

- Maak een tarball van de huidige workspace:

`bun pm pack`

- Toon het pad naar de `bin`-map:

`bun pm bin`

- Toon de standaard vertrouwde afhankelijkheden:

`bun pm default-trusted`

- Toon de gebruikersnaam voor de npm-registry:

`bun pm whoami`

- Genereer en toon de hash van het huidige lockfile:

`bun pm hash`

- Toon de huidige niet-vertrouwde afhankelijkheden die scripts bevatten:

`bun pm untrusted`

- Migreer het lockfile van een andere pakketbeheerder zonder iets te installeren:

`bun pm migrate`

- Toon een eigenschap uit `package.json`:

`bun pm pkg get {{eigenschap}}`
