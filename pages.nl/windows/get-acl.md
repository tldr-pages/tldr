# Get-Acl

> Haal de beveiligingsdescriptor op van een bron, zoals een bestand of registersleutel.
> Opmerking: dit commando kan alleen gebruikt worden via PowerShell.
> Meer informatie: <https://learn.microsoft.com/powershell/module/microsoft.powershell.security/get-acl>.

- Toon de ACL van een specifieke map:

`Get-Acl {{pad\naar\map}}`

- Haal de ACL van een registersleutel op:

`Get-Acl -Path {{HKLM:\System\CurrentControlSet\Control}} | Format-List`
