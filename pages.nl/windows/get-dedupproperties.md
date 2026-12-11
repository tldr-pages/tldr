# Get-DedupProperties

> Haal informatie over gegevensontdubbeling (Data Deduplication) op.
> Opmerking: dit commando kan alleen gebruikt worden via PowerShell.
> Meer informatie: <https://learn.microsoft.com/powershell/module/storage/get-dedupproperties>.

- Haal de informatie over gegevensontdubbeling van het station op:

`Get-DedupProperties -DriveLetter 'C'`

- Haal de informatie over gegevensontdubbeling van het station op met het stationslabel:

`Get-DedupProperties -FileSystemLabel 'Label'`

- Haal de informatie over gegevensontdubbeling van het station op met het invoerobject:

`Get-DedupProperties -InputObject $(Get-Volume -DriveLetter 'E')`
