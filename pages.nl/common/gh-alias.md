# gh alias

> Beheer aliassen voor GitHub CLI-commando's.
> Meer informatie: <https://cli.github.com/manual/gh_alias>.

- Toon alle aliassen die `gh` gebruikt:

`gh alias {{[ls|list]}}`

- Maak een alias voor een `gh`-subcommando aan:

`gh alias set {{pv}} '{{pr view}}'`

- Stel een shellcommando in als `gh`-subcommando:

`gh alias set {{[-s|--shell]}} {{alias_naam}} {{commando}}`

- Verwijder een commandosnelkoppeling:

`gh alias delete {{alias_naam}}`

- Toon de help van het subcommando:

`gh alias`
