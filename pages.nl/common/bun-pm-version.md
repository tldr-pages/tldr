# bun pm version

> Beheer het veld `version` in `package.json`.
> Meer informatie: <https://bun.com/docs/pm/cli/pm#version>.

- Toon de huidige pakketversie:

`bun pm version`

- Stel een specifieke versie in:

`bun pm version {{9.0.1}}`

- Verhoog de versie met een semantisch versietype:

`bun pm version {{major|minor|patch|premajor|preminor|prepatch|prerelease}}`

- Stel de versie in op basis van Git-tags:

`bun pm version from-git`
