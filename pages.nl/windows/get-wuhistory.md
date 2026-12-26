# Get-WUHistory

> Haal de geschiedenis van geïnstalleerde updates van Windows Update op. Onderdeel van de externe `PSWindowsUpdate`-module.
> Dit commando kan alleen worden uitgevoerd onder PowerShell.
> Meer informatie: <https://github.com/mgajda83/PSWindowsUpdate>.

- Haal de lijst met updategeschiedenis op:

`Get-WUHistory`

- Toon de laatste 10 geïnstalleerde updates:

`Get-WUHistory -Last 10`

- Toon alle updates die vanaf een bepaalde datum tot vandaag zijn geïnstalleerd:

`Get-WUHistory -MaxDate {{datum}}`

- Toon alle updates die in de afgelopen 24 uur zijn geïnstalleerd:

`Get-WUHistory -MaxDate (Get-Date).AddDays(-1)`

- Verstuur de resultaten per e-mail (SMTP):

`Get-WUHistory -SendReport -PSWUSettings @{SmtpServer="{{smtp_server}}"; Port={{smtp_poort}} From="{{e-mail_afzender}}" To="{{e-mail_ontvanger}}"}`
