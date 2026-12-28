# bun update

> Werk afhankelijkheden in een Bun-project bij.
> Meer informatie: <https://bun.com/docs/pm/cli/update>.

- Werk alle afhankelijkheden bij:

`bun update`

- Werk bij naar de nieuwste versie, ongeacht de compatibiliteit:

`bun update --latest`

- Werk een specifieke afhankelijkheid bij:

`bun update {{pakketnaam}}`

- Werk een afhankelijkheid bij naar een specifieke versie:

`bun update {{pakketnaam}}@{{versie}}`

- Werk pakketten interactief bij:

`bun update {{[-i|--interactive]}}`

- Werk afhankelijkheden recursief bij in alle workspaces:

`bun update {{[-r|--recursive]}}`

- Werk afhankelijkheden interactief en recursief bij:

`bun update {{[-i|--interactive]}} {{[-r|--recursive]}}`
