# npm hook

> Beheer hooks van de `npm`-registry voor pakketten.
> Opmerking: dit commando is verouderd.
> Meer informatie: <https://docs.npmjs.com/cli/v10/hook/>.

- Toon alle actieve hooks:

`npm hook ls`

- Voeg een nieuwe hook voor een pakket toe:

`npm hook add {{pakketnaam}} {{gebeurtenis}} {{doel_url}}`

- Verwijder een specifieke hook op basis van zijn ID:

`npm hook rm {{hook_id}}`

- Werk een hook bij met nieuwe informatie:

`npm hook update {{hook_id}} {{doel_url}}`
