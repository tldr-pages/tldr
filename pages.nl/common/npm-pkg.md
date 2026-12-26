# npm pkg

> Toon of wijzig eigenschappen van `package.json`.
> Meer informatie: <https://docs.npmjs.com/cli/npm-pkg/>.

- Haal de waarde van een specifieke eigenschap op:

`npm pkg get {{naam}}`

- Haal meerdere eigenschappen tegelijk op:

`npm pkg get {{naam|versie|...}}`

- Haal meerdere waarden op uit alle werkruimtes:

`npm pkg get {{naam}} {{versie}} {{[--ws|--workspaces]}}`

- Haal de waarde van een geneste eigenschap of arrayeigenschap op:

`npm pkg get {{contributors[0].email}}`

- Stel een eigenschap in op een specifieke waarde:

`npm pkg set {{eigenschap}}={{waarde}}`

- Stel meerdere eigenschappen tegelijk in:

`npm pkg set {{eigenschap1}}={{waarde1}} {{eigenschap2}}={{waarde2}}`

- Verwijder een eigenschap uit `package.json`:

`npm pkg delete {{scripts.build}}`

- Herstel veelvoorkomende fouten in `package.json` automatisch:

`npm pkg fix`
