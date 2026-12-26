# npm diff

> Vergelijk pakketversies uit de `npm`-registry en toon de verschillen.
> Vergelijkbaar met `git diff`.
> Meer informatie: <https://docs.npmjs.com/cli/npm-diff/>.

- Vergelijk twee specifieke pakketversies:

`npm diff --diff {{pakketnaam}}@{{versie1}} --diff {{pakketnaam}}@{{versie2}}`

- Vergelijk huidige lokale pakketten met de nieuwste gepubliceerde versie:

`npm diff`

- Vergelijk het huidige lokale pakket met een specifieke versie:

`npm diff --diff {{pakketnaam}}@{{versie}}`

- Vergelijk een pakket in de huidige map met de versie in de registry:

`npm diff --diff {{pakketnaam}}`

- Toon alleen bestandsnamen die verschillen:

`npm diff --diff-name-only --diff {{pakketnaam}}@{{versie1}} --diff {{pakketnaam}}@{{versie2}}`

- Vergelijk alleen specifieke bestanden of mappen:

`npm diff {{pad/naar/bestand_of_map}} --diff {{pakketnaam}}@{{versie1}} --diff {{pakketnaam}}@{{versie2}}`

- Negeer witruimte bij het vergelijken:

`npm diff --diff-ignore-all-space --diff {{pakketnaam}}@{{versie1}} --diff {{pakketnaam}}@{{versie2}}`
