# pueue kill

> Beëindig draaiende taken of hele groepen.
> Meer informatie: <https://github.com/Nukesor/pueue#how-to-use-it>.

- Beëindig alle taken in de standaardgroep:

`pueue kill`

- Beëindig een specifieke taak:

`pueue kill {{taak_id}}`

- Beëindig een taak en al zijn kindprocessen:

`pueue kill --children {{taak_id}}`

- Beëindig alle taken in een groep en pauzeer de groep:

`pueue kill {{[-g|--group]}} {{groepsnaam}}`

- Beëindig alle taken in alle groepen en pauzeer alle groepen:

`pueue kill {{[-a|--all]}}`
