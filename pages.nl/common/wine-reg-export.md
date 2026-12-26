# wine reg export

> Exporteer sleutels, waarden en gegevens uit het Wine-register naar een `.reg`-bestand.
> Meer informatie: <https://learn.microsoft.com/windows-server/administration/windows-commands/reg-export>.

- Exporteer een registersleutel en zijn subsleutels naar een bestand:

`wine reg export '{{HKEY_CURRENT_USER\pad\naar\sleutel}}' {{pad/naar/bestand.reg}}`

- Exporteer een volledige registerhive naar een bestand:

`wine reg export {{HKEY_CURRENT_USER}} {{pad/naar/bestand.reg}}`

- Overschrijf het uitvoerbestand als het al bestaat, zonder te vragen:

`wine reg export '{{HKEY_CURRENT_USER\pad\naar\sleutel}}' {{pad/naar/bestand.reg}} /y`

- Toon de help:

`wine reg export /?`
