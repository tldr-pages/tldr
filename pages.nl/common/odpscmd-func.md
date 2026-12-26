# odpscmd func

> Beheer functies in ODPS (Open Data Processing Service).
> Meer informatie: <https://www.alibabacloud.com/help/en/maxcompute/user-guide/maxcompute-client>.

- [Interactief] Toon functies in het huidige project:

`list functions;`

- [Interactief] Maak een Java-functie aan met een `.jar`-resource:

`create function {{functienaam}} as {{pad.naar.pakket.Func}} using '{{pakket.jar}}';`

- [Interactief] Maak een Python-functie aan met een `.py`-resource:

`create function {{functienaam}} as {{script.Func}} using '{{script.py}}';`

- [Interactief] Verwijder een functie:

`drop function {{functienaam}};`
