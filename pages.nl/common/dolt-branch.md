# dolt branch

> Beheer Dolt-branches.
> Meer informatie: <https://docs.dolthub.com/cli-reference/cli#dolt-branch>.

- Toon lokale branches (de huidige branch is gemarkeerd met `*`):

`dolt branch`

- Toon alle lokale en externe branches:

`dolt branch {{[-A|--all]}}`

- Maak een nieuwe branch aan op basis van de huidige branch:

`dolt branch {{branchnaam}}`

- Maak een nieuwe branch aan met de opgegeven commit als laatste:

`dolt branch {{branchnaam}} {{commit}}`

- Hernoem een branch:

`dolt branch {{[-m|--move]}} {{branchnaam1}} {{branchnaam2}}`

- Dupliceer een branch:

`dolt branch {{[-c|--copy]}} {{branchnaam1}} {{branchnaam2}}`

- Verwijder een branch:

`dolt branch {{[-d|--delete]}} {{branchnaam}}`

- Toon de naam van de huidige branch:

`dolt branch --show-current`
