# reg add

> Voeg nieuwe sleutels en hun waarden toe aan het register.
> Meer informatie: <https://learn.microsoft.com/windows-server/administration/windows-commands/reg-add>.

- Voeg een nieuwe registersleutel toe:

`reg add {{sleutelnaam}}`

- Voeg een nieuwe [w]aarde toe onder een specifieke sleutel:

`reg add {{sleutelnaam}} /v {{waarde}}`

- Voeg een nieuwe waarde toe met specifieke [g]egevens:

`reg add {{sleutelnaam}} /d {{gegevens}}`

- Voeg een nieuwe waarde toe aan een sleutel met een specifiek gegevens[t]ype:

`reg add {{sleutelnaam}} /t REG_{{SZ|MULTI_SZ|DWORD_BIG_ENDIAN|DWORD|BINARY|DWORD_LITTLE_ENDIAN|LINK|FULL_RESOURCE_DESCRIPTOR|EXPAND_SZ}}`

- Overschrijf de bestaande registerwaarde [f]orceer (zonder bevestiging):

`reg add {{sleutelnaam}} /f`
