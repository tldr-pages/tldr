# reg save

> Sla een registersleutel, zijn subsleutels en waarden op in een native `.hiv`-bestand.
> Meer informatie: <https://learn.microsoft.com/windows-server/administration/windows-commands/reg-save>.

- Sla een registersleutel, zijn subsleutels en waarden op in een specifiek bestand:

`reg save {{sleutelnaam}} {{pad\naar\bestand.hiv}}`

- Overschrijf een bestaand bestand geforceerd (ga uit van [y]es):

`reg save {{sleutelnaam}} {{pad\naar\bestand.hiv}} /y`
