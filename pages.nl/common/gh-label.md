# gh label

> Werk met GitHub-labels.
> Meer informatie: <https://cli.github.com/manual/gh_label>.

- Toon labels van de repository in de huidige map:

`gh label {{[ls|list]}}`

- Bekijk labels van de repository in de huidige map in de standaardwebbrowser:

`gh label {{[ls|list]}} {{[-w|--web]}}`

- Maak een label aan met een specifieke naam, beschrijving en kleur in hexadecimaal formaat voor de repository in de huidige map:

`gh label create {{naam}} {{[-d|--description]}} "{{beschrijving}}" {{[-c|--color]}} {{kleur_hex}}`

- Verwijder een label van de repository in de huidige map en vraag om bevestiging:

`gh label delete {{naam}}`

- Werk de naam en beschrijving van een specifiek label van de repository in de huidige map bij:

`gh label edit {{naam}} {{[-n|--name]}} {{nieuwe_naam}} {{[-d|--description]}} "{{beschrijving}}"`

- Kloon labels van een specifieke repository naar de repository in de huidige map:

`gh label clone {{eigenaar}}/{{repository}}`

- Toon de help voor een subcommando:

`gh label {{subcommando}} {{[-h|--help]}}`
