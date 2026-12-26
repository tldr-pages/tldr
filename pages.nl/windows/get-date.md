# Get-Date

> Haal de huidige datum en tijd op.
> Opmerking: dit commando kan alleen gebruikt worden via PowerShell.
> Meer informatie: <https://learn.microsoft.com/powershell/module/microsoft.powershell.utility/get-date>.

- Toon de huidige datum en tijd:

`Get-Date`

- Toon de huidige datum en tijd met een .NET-formaatspecificatie:

`Get-Date -Format "{{yyyy-MM-dd HH:mm:ss}}"`

- Toon de huidige datum en tijd in UTC en ISO 8601-formaat:

`(Get-Date).ToUniversalTime()`

- Converteer een Unix-tijdstempel:

`Get-Date -UnixTimeSeconds {{1577836800}}`
