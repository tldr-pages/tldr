# bun pm pkg

> Beheer `package.json`-gegevens met de bewerkingen `get`, `set`, `delete` en `fix`.
> Meer informatie: <https://bun.com/docs/pm/cli/pm#pkg>.

- Toon alle eigenschappen uit `package.json`:

`bun pm pkg get`

- Toon één eigenschap:

`bun pm pkg get {{eigenschap}}`

- Toon meerdere eigenschappen:

`bun pm pkg get {{eigenschap1 eigenschap2 eigenschap3 ...}}`

- Toon een geneste eigenschap:

`bun pm pkg get {{eigenschap}}.{{attribuut}}`

- Stel een eigenschap in:

`bun pm pkg set {{eigenschap}}="{{waarde}}"`

- Verwijder een eigenschap:

`bun pm pkg delete {{eigenschap}}`

- Los veelvoorkomende problemen in `package.json` automatisch op:

`bun pm pkg fix`
