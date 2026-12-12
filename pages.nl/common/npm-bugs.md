# npm bugs

> Meld bugs voor een pakket in een webbrowser.
> Probeert de URL van de bugtracker of het supportadres van het pakket te openen.
> Meer informatie: <https://docs.npmjs.com/cli/npm-bugs/>.

- Meld bugs voor een specifiek pakket door de bugtracker van het opgegeven pakket te openen:

`npm bugs {{pakketnaam}}`

- Open de bugtracker van het huidige pakket door een `package.json`-bestand te zoeken en de naam daaruit te gebruiken:

`npm bugs`

- Configureer de browser waarmee URL's worden geopend door je voorkeursbrowser voor `npm`-commando's in te stellen:

`npm {{[c|config]}} set browser {{browsernaam}}`

- Beheer het openen van URL's: stel `browser` in op `true` voor de standaard URL-opener van het systeem, of op `false` om URL's in de terminal te tonen:

`npm {{[c|config]}} set browser {{true|false}}`
