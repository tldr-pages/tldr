# odpscmd inst

> Beheer instanties in ODPS (Open Data Processing Service).
> Meer informatie: <https://www.alibabacloud.com/help/en/maxcompute/user-guide/maxcompute-client>.

- [Interactief] Toon instanties die door de huidige gebruiker zijn aangemaakt:

`show instances;`

- [Interactief] Beschrijf de details van een instantie:

`desc instance {{instantie_id}};`

- [Interactief] Controleer de status van een instantie:

`status {{instantie_id}};`

- [Interactief] Wacht tot een instantie is beëindigd en toon tot dan toe log- en voortgangsinformatie:

`wait {{instantie_id}};`

- [Interactief] Beëindig een instantie geforceerd:

`kill {{instantie_id}};`
