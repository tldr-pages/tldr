# bun pm version

> Gestisci il campo `version` in `package.json`.
> Maggiori informazioni: <https://bun.com/docs/pm/cli/pm#version>.

- Mostra la versione corrente del pacchetto:

`bun pm version`

- Imposta una versione specifica:

`bun pm version {{9.0.1}}`

- Incrementa la versione usando un tipo di versione semantica:

`bun pm version {{major|minor|patch|premajor|preminor|prepatch|prerelease}}`

- Imposta la versione in base ai tag Git:

`bun pm version from-git`
