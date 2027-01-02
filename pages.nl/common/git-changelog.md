# git changelog

> Genereer een changelograpport op basis van commits en tags van de repository.
> Onderdeel van `git-extras`.
> Meer informatie: <https://manned.org/git-changelog>.

- Werk een bestaand `History.md`-bestand bij of maak het aan met de commitberichten sinds de laatste Git-tag:

`git changelog`

- Toon commits van de huidige versie:

`git changelog {{[-l|--list]}}`

- Toon een reeks commits vanaf de tag `2.1.0` tot nu:

`git changelog {{[-l|--list]}} {{[-s|--start-tag]}} 2.1.0`

- Toon een mooi opgemaakte reeks commits tussen de tag `0.5.0` en de tag `1.0.0`:

`git changelog {{[-s|--start-tag]}} 0.5.0 {{[-f|--final-tag]}} 1.0.0`

- Toon een mooi opgemaakte reeks commits tussen de commit `0b97430` en de tag `1.0.0`:

`git changelog --start-commit 0b97430 {{[-f|--final-tag]}} 1.0.0`

- Geef `CHANGELOG.md` op als uitvoerbestand:

`git changelog CHANGELOG.md`

- Vervang de inhoud van het huidige changelogbestand volledig:

`git changelog {{[-p|--prune-old]}}`
