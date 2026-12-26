# Get-FileHash

> Bereken cryptografische controlesommen voor een bestand.
> Opmerking: dit commando kan alleen gebruikt worden via PowerShell.
> Meer informatie: <https://learn.microsoft.com/powershell/module/microsoft.powershell.utility/get-filehash>.

- Bereken de SHA256-controlesom van een bestand:

`Get-FileHash {{pad\naar\bestand}}`

- Bereken de controlesom van een bestand met een opgegeven algoritme:

`Get-FileHash {{pad\naar\bestand}} -Algorithm {{SHA1|SHA256|SHA384|SHA512|MD5}}`

- Bereken de controlesom van een bestand met een verouderd algoritme (niet meer beschikbaar in PowerShell 6 of hoger):

`Get-FileHash {{pad\naar\bestand}} -Algorithm {{MACTripleDES|RIPEMD160}}`

- Controleer een bekende controlesom van een bestand:

`(Get-FileHash {{pad\naar\bestand}} -Algorithm {{SHA1|SHA256|SHA384|SHA512|MD5}}).Hash -eq "{{bekende_hash}}"`
