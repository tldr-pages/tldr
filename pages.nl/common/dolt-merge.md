# dolt merge

> Voeg twee of meer ontwikkelgeschiedenissen samen.
> Meer informatie: <https://docs.dolthub.com/cli-reference/cli#dolt-merge>.

- Neem wijzigingen van de genoemde commits over in de huidige branch:

`dolt merge {{branchnaam}}`

- Neem wijzigingen van de genoemde commits over in de huidige branch zonder de commitgeschiedenis bij te werken:

`dolt merge --squash {{branchnaam}}`

- Voeg een branch samen en maak een merge-commit aan, ook als de samenvoeging een fast-forward is:

`dolt merge --no-ff {{branchnaam}}`

- Voeg een branch samen en maak een merge-commit aan met een specifiek commitbericht:

`dolt merge --no-ff {{[-m|--message]}} "{{bericht}}" {{branchnaam}}`

- Breek het huidige conflictoplossingsproces af:

`dolt merge --abort`
