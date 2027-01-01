# git notes

> Voeg notities aan objecten toe of bekijk ze.
> Meer informatie: <https://git-scm.com/docs/git-notes>.

- Toon alle notities en de objecten waaraan ze gekoppeld zijn:

`git notes list`

- Toon alle notities die aan een bepaald object gekoppeld zijn (standaard `HEAD`):

`git notes list {{object}}`

- Toon de notities die aan een bepaald object gekoppeld zijn (standaard `HEAD`):

`git notes show {{object}}`

- Voeg een notitie toe aan een opgegeven object (opent de standaardtekstbewerker):

`git notes append {{object}}`

- Voeg een notitie toe aan een opgegeven object met opgave van het bericht:

`git notes append --message="{{berichttekst}}"`

- Bewerk een bestaande notitie (standaard `HEAD`):

`git notes edit {{object}}`

- Kopieer een notitie van het ene object naar het andere:

`git notes copy {{bronobject}} {{doelobject}}`

- Verwijder alle notities van een opgegeven object:

`git notes remove {{object}}`
