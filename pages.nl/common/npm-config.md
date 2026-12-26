# npm config

> Beheer de configuratie-instellingen van `npm`.
> Meer informatie: <https://docs.npmjs.com/cli/npm-config/>.

- Toon alle configuratie-instellingen:

`npm {{[c|config]}} list`

- Toon alle configuratie-instellingen als `JSON`:

`npm {{[c|config]}} list --json`

- Haal de waarde van een specifieke configuratiesleutel op:

`npm {{[c|config]}} get {{sleutel}}`

- Stel een configuratiesleutel in op een specifieke waarde:

`npm {{[c|config]}} set {{sleutel}} {{waarde}}`

- Verwijder een configuratiesleutel:

`npm {{[c|config]}} delete {{sleutel}}`

- Bewerk het npm-configuratiebestand in de standaardeditor (gebruik de vlag `--global` om de globale configuratie te bewerken):

`npm {{[c|config]}} edit`

- Probeer ongeldige configuratie-items te herstellen:

`npm {{[c|config]}} fix`
