# pueue start

> Hervat de uitvoering van taken of groepen taken.
> Zie ook: `pueue pause`.
> Meer informatie: <https://github.com/Nukesor/pueue#how-to-use-it>.

- Hervat alle taken in de standaardgroep:

`pueue start`

- Hervat een specifieke taak:

`pueue start {{taak_id}}`

- Hervat meerdere taken tegelijk:

`pueue start {{taak_id}} {{taak_id}}`

- Hervat alle taken en start hun kindprocessen:

`pueue start {{[-a|--all]}} --children`

- Hervat alle taken in een specifieke groep:

`pueue start group {{groepsnaam}}`
