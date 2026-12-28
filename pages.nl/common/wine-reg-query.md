# wine reg query

> Toon sleutels, waarden en gegevens in het Wine-register.
> Meer informatie: <https://gitlab.winehq.org/wine/wine/-/wikis/Commands>.

- Toon alle waarden direct onder een sleutel:

`wine reg query '{{HKEY_CURRENT_USER\pad\naar\sleutel}}'`

- Toon een specifieke waarde ([v]) van een sleutel:

`wine reg query '{{HKEY_CURRENT_USER\pad\naar\sleutel}}' /v {{waardenaam}}`

- Toon de standaardwaarde (zonder naam) van een sleutel:

`wine reg query '{{HKEY_CURRENT_USER\pad\naar\sleutel}}' /ve`

- Toon recursief een sleutel met al zijn subsleutels ([s]) en waarden:

`wine reg query '{{HKEY_CURRENT_USER\pad\naar\sleutel}}' /s`

- Toon de help:

`wine reg query /?`
