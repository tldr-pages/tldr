# npm adduser

> Voeg een gebruikersaccount voor de registry toe.
> Meer informatie: <https://docs.npmjs.com/cli/v11/npm-adduser>.

- Maak een nieuwe gebruiker aan in de opgegeven registry en sla de inloggegevens op in `.npmrc`:

`npm adduser --registry {{registry_url}}`

- Log in bij een privéregistry met een specifieke scope:

`npm login --scope {{@organisatie}} --registry {{https://registry.voorbeeld.nl}}`

- Log uit bij een specifieke scope en verwijder het authenticatietoken:

`npm logout --scope {{@organisatie}}`

- Maak tijdens de initialisatie een pakket met scope aan:

`npm init --scope {{@organisatie}} {{[-y|--yes]}}`
