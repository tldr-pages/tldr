# Get-ChildItem

> Toon de items in een map.
> Opmerking: dit commando kan alleen gebruikt worden via PowerShell.
> Meer informatie: <https://learn.microsoft.com/powershell/module/microsoft.powershell.management/get-childitem>.

- Toon alle niet-verborgen items in de huidige map:

`Get-ChildItem`

- Toon alleen mappen in de huidige map:

`Get-ChildItem -Directory`

- Toon alleen bestanden in de huidige map:

`Get-ChildItem -File`

- Toon items in de huidige map, inclusief verborgen items:

`Get-ChildItem -Hidden`

- Toon items in een andere map dan de huidige:

`Get-ChildItem -Path {{pad\naar\map}}`
