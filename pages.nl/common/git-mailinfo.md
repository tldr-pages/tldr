# git mailinfo

> Haal patch- en auteursinformatie uit één e-mailbericht.
> Meer informatie: <https://git-scm.com/docs/git-mailinfo>.

- Haal de patch en auteursgegevens uit een e-mailbericht:

`git mailinfo {{bericht|patch}}`

- Haal ze op, maar verwijder witruimte aan het begin en het einde:

`git mailinfo -k {{bericht|patch}}`

- Verwijder alles in de body vóór een scissors-regel (bijv. "-->* --") en haal het bericht of de patch op:

`git mailinfo --scissors {{bericht|patch}}`
