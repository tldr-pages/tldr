# tlmgr pinning

> De pinning-actie beheert het pinning-bestand.
> Meer informatie: <https://www.tug.org/texlive/doc/tlmgr.html#pinning>.

- Toon de huidige pinninggegevens:

`tlmgr pinning show`

- Pin de overeenkomende pakketten aan de opgegeven repository:

`tlmgr pinning add {{repository}} {{pakket1 pakket2 ...}}`

- Verwijder alle pakketten in het pinning-bestand die overeenkomen met de pakketten voor de opgegeven repository:

`tlmgr pinning remove {{repository}} {{pakket1 pakket2 ...}}`

- Verwijder alle pinninggegevens voor de opgegeven repository:

`tlmgr pinning remove {{repository}} --all`
