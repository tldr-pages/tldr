# odpscmd resource

> Beheer resources in ODPS (Open Data Processing Service).
> Meer informatie: <https://www.alibabacloud.com/help/en/maxcompute/user-guide/maxcompute-client>.

- [Interactief] Toon resources in het huidige project:

`list resources;`

- [Interactief] Voeg een bestandsresource toe:

`add file {{bestandsnaam}} as {{alias}};`

- [Interactief] Voeg een archiefresource toe:

`add archive {{archief.tar.gz}} as {{alias}};`

- [Interactief] Voeg een `.jar`-resource toe:

`add jar {{pakket.jar}};`

- [Interactief] Voeg een `.py`-resource toe:

`add py {{script.py}};`

- [Interactief] Verwijder een resource:

`drop resource {{resourcenaam}};`
