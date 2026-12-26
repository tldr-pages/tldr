# tlmgr generate

> Maak configuratiebestanden opnieuw aan op basis van lokaal opgeslagen informatie.
> Meer informatie: <https://www.tug.org/texlive/doc/tlmgr.html#generate>.

- Maak het configuratiebestand opnieuw aan en sla het op in een specifieke locatie:

`tlmgr generate --dest {{uitvoerbestand}}`

- Maak het configuratiebestand opnieuw aan met een lokaal configuratiebestand:

`tlmgr generate --localcfg {{lokaal_configuratiebestand}}`

- Voer benodigde programma's uit na het opnieuw opbouwen van configuratiebestanden:

`tlmgr generate --rebuild-sys`
