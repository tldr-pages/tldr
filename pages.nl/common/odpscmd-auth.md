# odpscmd auth

> Gebruikersbevoegdheden in ODPS (Open Data Processing Service).
> Meer informatie: <https://www.alibabacloud.com/help/en/maxcompute/user-guide/maxcompute-client>.

- [Interactief] Voeg een gebruiker toe aan het huidige project:

`add user {{gebruikersnaam}};`

- [Interactief] Ken een reeks bevoegdheden toe aan een gebruiker:

`grant {{actielijst}} on {{objecttype}} {{objectnaam}} to user {{gebruikersnaam}};`

- [Interactief] Toon de bevoegdheden van een gebruiker:

`show grants for {{gebruikersnaam}};`

- [Interactief] Maak een gebruikersrol aan:

`create role {{rolnaam}};`

- [Interactief] Ken een reeks bevoegdheden toe aan een rol:

`grant {{actielijst}} on {{objecttype}} {{objectnaam}} to role {{rolnaam}};`

- [Interactief] Beschrijf de bevoegdheden van een rol:

`desc role {{rolnaam}};`

- [Interactief] Ken een rol toe aan een gebruiker:

`grant {{rolnaam}} to {{gebruikersnaam}};`
