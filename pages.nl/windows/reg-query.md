# reg query

> Toon de waarden van sleutels en subsleutels in het register.
> Meer informatie: <https://learn.microsoft.com/windows-server/administration/windows-commands/reg-query>.

- Toon alle waarden van een sleutel:

`reg query {{sleutelnaam}}`

- Toon een specifieke [w]aarde van een sleutel:

`reg query {{sleutelnaam}} /v {{waarde}}`

- Toon alle waarden van een sleutel en zijn [s]ubsleutels:

`reg query {{sleutelnaam}} /s`

- Zoek ([f]ind) naar sleutels en waarden die overeenkomen met een specifiek patroon:

`reg query {{sleutelnaam}} /f "{{zoekpatroon}}"`

- Toon een waarde van een sleutel die overeenkomt met een opgegeven gegevens[t]ype:

`reg query {{sleutelnaam}} /t REG_{{SZ|MULTI_SZ|EXPAND_SZ|DWORD|BINARY|NONE}}`

- Zoek alleen in [g]egevens:

`reg query {{sleutelnaam}} /d`

- Zoek alleen in sleutelnamen ([k]ey):

`reg query {{sleutelnaam}} /f "{{zoekpatroon}}" /k`

- Zoek hoofdlettergevoelig ([c]ase) naar een exacte ([e]xact) overeenkomst:

`reg query {{sleutelnaam}} /c /e`
