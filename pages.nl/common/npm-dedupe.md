# npm dedupe

> Verminder duplicatie in de map `node_modules`.
> Meer informatie: <https://docs.npmjs.com/cli/npm-dedupe/>.

- Ontdubbel pakketten in `node_modules`:

`npm {{[ddp|dedupe]}}`

- Volg `package-lock.json` of `npm-shrinkwrap.json` tijdens het ontdubbelen:

`npm {{[ddp|dedupe]}} --lock`

- Voer het ontdubbelen uit in strikte modus:

`npm {{[ddp|dedupe]}} --strict`

- Sla optionele/peer-afhankelijkheden over tijdens het ontdubbelen:

`npm {{[ddp|dedupe]}} --omit {{optional|peer}}`

- Schakel gedetailleerde logging in voor probleemoplossing:

`npm {{[ddp|dedupe]}} --loglevel verbose`

- Beperk het ontdubbelen tot een specifiek pakket:

`npm {{[ddp|dedupe]}} {{pakketnaam}}`
