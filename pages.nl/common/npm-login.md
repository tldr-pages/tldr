# npm login

> Log in op een gebruikersaccount van de registry.
> Zie ook: `npm logout`.
> Meer informatie: <https://docs.npmjs.com/cli/npm-login/>.

- Log in op een gebruikersaccount van de registry en sla de inloggegevens op in het bestand `.npmrc`:

`npm login`

- Log in via een aangepaste registry:

`npm login --registry {{registry_url}}`

- Log in met een specifieke authenticatiestrategie:

`npm login --auth-type {{legacy|web}}`
