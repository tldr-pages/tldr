# tlmgr option

> Beheerder van TeX Live-instellingen.
> Meer informatie: <https://www.tug.org/texlive/doc/tlmgr.html#option>.

- Toon alle TeX Live-instellingen:

`tlmgr option showall`

- Toon alle momenteel ingestelde TeX Live-instellingen:

`tlmgr option show`

- Toon alle TeX Live-instellingen in JSON-formaat:

`tlmgr option showall --json`

- Toon de waarde van een specifieke TeX Live-instelling:

`tlmgr option {{instelling}}`

- Wijzig de waarde van een specifieke TeX Live-instelling:

`tlmgr option {{instelling}} {{waarde}}`

- Stel TeX Live in om toekomstige updates van het internet te halen na installatie vanaf dvd:

`tlmgr option {{repository}} {{https://mirror.ctan.org/systems/texlive/tlnet}}`
