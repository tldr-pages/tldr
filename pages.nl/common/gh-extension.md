# gh extension

> Beheer extensies voor de GitHub CLI.
> Meer informatie: <https://cli.github.com/manual/gh_extension>.

- Initialiseer een nieuw GitHub CLI-extensieproject in een map met dezelfde naam:

`gh {{[ext|extension]}} create {{extensie_naam}}`

- Installeer een extensie uit een GitHub-repository:

`gh {{[ext|extension]}} install {{eigenaar}}/{{repository}}`

- Toon geïnstalleerde extensies:

`gh {{[ext|extension]}} {{[ls|list]}}`

- Upgrade een specifieke extensie:

`gh {{[ext|extension]}} upgrade {{extensie_naam}}`

- Upgrade alle extensies:

`gh {{[ext|extension]}} upgrade --all`

- Verwijder een extensie:

`gh {{[ext|extension]}} remove {{extensie_naam}}`

- Toon help over een subcommando:

`gh {{[ext|extension]}} {{subcommando}} {{[-h|--help]}}`
