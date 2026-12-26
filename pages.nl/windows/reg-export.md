# reg export

> Exporteer de opgegeven subsleutels en waarden naar een `.reg`-bestand.
> Meer informatie: <https://learn.microsoft.com/windows-server/administration/windows-commands/reg-export>.

- Exporteer alle subsleutels en waarden van een specifieke sleutel:

`reg export {{sleutelnaam}} {{pad\naar\bestand.reg}}`

- Overschrijf een bestaand bestand geforceerd (ga uit van [y]es):

`reg export {{sleutelnaam}} {{pad\naar\bestand.reg}} /y`
