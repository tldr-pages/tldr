# Get-WUApiVersion

> Haal de versie van de Windows Update Agent op. Onderdeel van de externe `PSWindowsUpdate`-module.
> Dit commando kan alleen worden uitgevoerd onder PowerShell.
> Meer informatie: <https://github.com/mgajda83/PSWindowsUpdate>.

- Haal de momenteel geïnstalleerde versie van de Windows Update Agent op:

`Get-WUApiVersion`

- Verstuur de huidige configuratiegegevens per e-mail (SMTP):

`Get-WUApiVersion -SendReport -PSWUSettings @{SmtpServer="{{smtp_server}}"; Port={{smtp_poort}} From="{{e-mail_afzender}}" To="{{e-mail_ontvanger}}"}`
