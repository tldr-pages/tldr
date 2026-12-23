# tlmgr repository

> Beheer repositories van een TeX Live-installatie.
> Meer informatie: <https://www.tug.org/texlive/doc/tlmgr.html#repository>.

- Toon alle geconfigureerde repositories en hun tags (indien ingesteld):

`tlmgr repository list`

- Toon alle pakketten die in een specifieke repository beschikbaar zijn:

`tlmgr repository list {{pad|url|tag}}`

- Voeg een nieuwe repository toe met een specifieke tag (de tag is niet verplicht):

`sudo tlmgr repository add {{pad|url}} {{tag}}`

- Verwijder een specifieke repository:

`sudo tlmgr repository remove {{pad|url|tag}}`

- Stel een nieuwe lijst met repositories in en overschrijf de vorige lijst:

`sudo tlmgr repository set {{pad|url|tag}}#{{tag}} {{pad|url|tag}}#{{tag}} {{...}}`

- Toon de verificatiestatus van alle geconfigureerde repositories:

`tlmgr repository status`
