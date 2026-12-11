# pueue pause

> Pauzeer draaiende taken of groepen.
> Zie ook: `pueue start`.
> Meer informatie: <https://github.com/Nukesor/pueue#how-to-use-it>.

- Pauzeer alle taken in de standaardgroep:

`pueue pause`

- Pauzeer een draaiende taak:

`pueue pause {{taak_id}}`

- Pauzeer een draaiende taak en stop al zijn directe kindprocessen:

`pueue pause --children {{taak_id}}`

- Pauzeer alle taken in een groep en voorkom dat er nieuwe taken worden gestart:

`pueue pause {{[-g|--group]}} {{groepsnaam}}`

- Pauzeer alle taken en voorkom dat groepen nieuwe taken starten:

`pueue pause {{[-a|--all]}}`
