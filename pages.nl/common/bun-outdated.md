# bun outdated

> Toon afhankelijkheden waarvan een nieuwere versie beschikbaar is.
> Meer informatie: <https://bun.com/docs/pm/cli/outdated>.

- Toon alle verouderde afhankelijkheden in het huidige project:

`bun outdated`

- Controleer of een specifiek pakket verouderd is:

`bun outdated {{pakket}}`

- Toon verouderde afhankelijkheden die overeenkomen met een `glob`-patroon:

`bun outdated "{{patroon}}"`

- Toon verouderde afhankelijkheden voor specifieke workspaces:

`bun outdated {{[-F|--filter]}} "{{workspace_patroon}}"`

- Controleer recursief alle workspaces in een monorepo:

`bun outdated {{[-r|--recursive]}}`
