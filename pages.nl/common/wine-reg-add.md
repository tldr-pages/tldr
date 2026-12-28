# wine reg add

> Voeg nieuwe sleutels en waarden toe aan het Wine-register.
> Meer informatie: <https://learn.microsoft.com/windows-server/administration/windows-commands/reg-add>.

- Voeg een nieuwe registersleutel toe:

`wine reg add '{{HKEY_CURRENT_USER\pad\naar\sleutel}}'`

- Voeg een waarde ([v]) met specifieke gegevens ([d]) toe onder een sleutel:

`wine reg add '{{HKEY_CURRENT_USER\pad\naar\sleutel}}' /v {{waardenaam}} /d {{gegevens}}`

- Voeg een waarde toe met een specifiek gegevens[t]ype (standaard `REG_SZ`):

`wine reg add '{{HKEY_CURRENT_USER\pad\naar\sleutel}}' /v {{waardenaam}} /t {{REG_SZ|REG_DWORD|REG_QWORD|REG_BINARY|REG_MULTI_SZ|REG_EXPAND_SZ|REG_NONE}} /d {{gegevens}}`

- Stel de standaardwaarde (zonder naam) van een sleutel in:

`wine reg add '{{HKEY_CURRENT_USER\pad\naar\sleutel}}' /ve /d {{gegevens}}`

- Voeg een `REG_MULTI_SZ`-waarde toe en geef het [s]cheidingsteken voor de tekenreeksen op:

`wine reg add '{{HKEY_CURRENT_USER\pad\naar\sleutel}}' /v {{waardenaam}} /t REG_MULTI_SZ /s {{#}} /d '{{tekenreeks1#tekenreeks2#tekenreeks3}}'`

- Overschrijf geforceerd ([f]) een bestaande waarde zonder om bevestiging te vragen:

`wine reg add '{{HKEY_CURRENT_USER\pad\naar\sleutel}}' /v {{waardenaam}} /d {{gegevens}} /f`

- Toon de help:

`wine reg add /?`
