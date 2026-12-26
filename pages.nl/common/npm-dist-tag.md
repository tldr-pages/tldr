# npm dist-tag

> Beheer distributietags van pakketten.
> Meer informatie: <https://docs.npmjs.com/cli/npm-dist-tag/>.

- Toon alle distributietags van een pakket:

`npm dist-tag ls {{pakketnaam}}`

- Toon alle distributietags van het huidige pakket:

`npm dist-tag ls`

- Voeg een distributietag toe aan een specifieke pakketversie:

`npm dist-tag add {{pakketnaam}}@{{versie}} {{tag}}`

- Verwijder een distributietag van een pakket:

`npm dist-tag rm {{pakketnaam}} {{tag}}`

- Voeg een tag toe met de geconfigureerde tag uit de npm-configuratie:

`npm dist-tag add {{pakketnaam}}@{{versie}}`

- Voeg een tag toe met tweestapsverificatie:

`npm dist-tag add {{pakketnaam}}@{{versie}} {{tag}} --otp {{eenmalig_wachtwoord}}`
