# wine reg delete

> Verwijder sleutels en waarden uit het Wine-register.
> Meer informatie: <https://learn.microsoft.com/windows-server/administration/windows-commands/reg-delete>.

- Verwijder een registersleutel en al zijn waarden:

`wine reg delete '{{HKEY_CURRENT_USER\pad\naar\sleutel}}'`

- Verwijder een specifieke waarde ([v]) onder een sleutel:

`wine reg delete '{{HKEY_CURRENT_USER\pad\naar\sleutel}}' /v {{waardenaam}}`

- Verwijder de standaardwaarde (zonder naam) van een sleutel:

`wine reg delete '{{HKEY_CURRENT_USER\pad\naar\sleutel}}' /ve`

- Verwijder alle waarden onder een sleutel zonder de sleutel zelf te verwijderen:

`wine reg delete '{{HKEY_CURRENT_USER\pad\naar\sleutel}}' /va`

- Verwijder geforceerd ([f]) zonder om bevestiging te vragen:

`wine reg delete '{{HKEY_CURRENT_USER\pad\naar\sleutel}}' /f`

- Toon de help:

`wine reg delete /?`
