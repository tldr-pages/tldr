# Set-Date

> Wijzig de systeemtijd van de computer naar een door jou opgegeven tijd.
> Opmerking: dit commando kan alleen gebruikt worden via PowerShell.
> Meer informatie: <https://learn.microsoft.com/powershell/module/microsoft.powershell.utility/set-date>.

- Voeg drie dagen toe aan de systeemdatum:

`Set-Date -Date (Get-Date).AddDays(3)`

- Zet de systeemklok 10 minuten terug:

`Set-Date -Adjust -0:10:0 -DisplayHint Time`

- Voeg 90 minuten toe aan de systeemklok:

`$90mins = New-TimeSpan -Minutes 90; Set-Date -Adjust $90mins`
