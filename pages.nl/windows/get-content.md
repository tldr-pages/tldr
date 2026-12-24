# Get-Content

> Haal de inhoud op van het item op de opgegeven locatie.
> Opmerking: dit commando kan alleen gebruikt worden via PowerShell.
> Meer informatie: <https://learn.microsoft.com/powershell/module/microsoft.powershell.management/get-content>.

- Toon de inhoud van een bestand:

`Get-Content -Path {{pad\naar\bestand}}`

- Toon de eerste regels van een bestand:

`Get-Content -Path {{pad\naar\bestand}} -TotalCount {{10}}`

- Toon de inhoud van het bestand en blijf eruit lezen totdat `<Ctrl c>` wordt ingedrukt:

`Get-Content -Path {{pad\naar\bestand}} -Wait`
