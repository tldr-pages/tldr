# Get-Command

> Toon beschikbare commando's in de huidige PowerShell-sessie en haal ze op.
> Dit commando kan alleen worden uitgevoerd via PowerShell.
> Meer informatie: <https://learn.microsoft.com/powershell/module/microsoft.powershell.core/get-command>.

- Toon alle beschikbare PowerShell-commando's (aliassen, cmdlets, functies) op de huidige computer:

`Get-Command`

- Toon alle beschikbare PowerShell-commando's in de huidige sessie:

`Get-Command -ListImported`

- Toon alleen PowerShell-aliassen/cmdlets/functies die beschikbaar zijn op de computer:

`Get-Command -Type {{Alias|Cmdlet|Function}}`

- Toon alleen programma's of commando's die beschikbaar zijn in PATH in de huidige sessie:

`Get-Command -Type Application`

- Toon alleen PowerShell-commando's op modulenaam, bijv. `Microsoft.PowerShell.Utility` voor hulpprogramma-commando's:

`Get-Command -Module {{module}}`

- Haal de informatie van een commando (bijv. versienummer of modulenaam) op via de naam:

`Get-Command {{commando}}`
