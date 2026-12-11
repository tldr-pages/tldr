# Set-Acl

> Wijzig de beveiligingsdescriptor van een opgegeven item, zoals een bestand of een registersleutel.
> Opmerking: dit commando kan alleen gebruikt worden via PowerShell.
> Meer informatie: <https://learn.microsoft.com/powershell/module/microsoft.powershell.security/set-acl>.

- Kopieer een beveiligingsdescriptor van het ene bestand naar het andere:

`$OriginAcl = Get-Acl -Path {{pad\naar\bestand}}; Set-Acl -Path {{pad\naar\bestand}} -AclObject $OriginAcl`

- Geef een descriptor door met de pipeline-operator:

`Get-Acl -Path {{pad\naar\bestand}} | Set-Acl -Path {{pad\naar\bestand}}`
