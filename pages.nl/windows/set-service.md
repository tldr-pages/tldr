# Set-Service

> Start, stop en onderbreek een service en wijzig de eigenschappen ervan.
> Opmerking: dit commando kan alleen gebruikt worden via PowerShell.
> Meer informatie: <https://learn.microsoft.com/powershell/module/microsoft.powershell.management/set-service>.

- Wijzig een weergavenaam:

`Set-Service -Name {{hostnaam}} -DisplayName "{{naam}}"`

- Wijzig het opstarttype van services:

`Set-Service -Name {{servicenaam}} -StartupType {{Automatic}}`

- Wijzig de beschrijving van een service:

`Set-Service -Name {{servicenaam}} -Description "{{beschrijving}}"`
