# wine reg

> Beheer sleutels en hun waarden in het Wine-register.
> Sommige subcommando's zoals `add`, `delete`, `query`, enz. hebben hun eigen documentatie.
> Meer informatie: <https://gitlab.winehq.org/wine/wine/-/wikis/Commands>.

- Voeg een waarde toe of overschrijf deze onder een sleutel (de sleutel wordt zo nodig aangemaakt):

`wine reg add '{{HKEY_CURRENT_USER\pad\naar\sleutel}}' /v {{waardenaam}} /d {{gegevens}} /f`

- Toon de waarden onder een sleutel:

`wine reg query '{{HKEY_CURRENT_USER\pad\naar\sleutel}}'`

- Verwijder een waarde van een sleutel:

`wine reg delete '{{HKEY_CURRENT_USER\pad\naar\sleutel}}' /v {{waardenaam}} /f`

- Kopieer een sleutel en al zijn subsleutels naar een nieuwe locatie:

`wine reg copy '{{HKEY_CURRENT_USER\pad\naar\bronsleutel}}' '{{HKEY_CURRENT_USER\pad\naar\doelsleutel}}' /s`

- Exporteer een sleutel en zijn subsleutels naar een `.reg`-bestand:

`wine reg export '{{HKEY_CURRENT_USER\pad\naar\sleutel}}' {{pad/naar/bestand.reg}}`

- Importeer registeritems uit een `.reg`-bestand:

`wine reg import {{pad/naar/bestand.reg}}`

- Toon de help:

`wine reg /?`
