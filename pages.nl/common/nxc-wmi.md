# nxc wmi

> Voer pentests uit op Windows Management Instrumentation (WMI) en buit het uit.
> Meer informatie: <https://www.netexec.wiki/wmi-protocol/password-spraying>.

- Zoek naar geldige inloggegevens door elke combinatie uit de opgegeven lijsten met gebruikersnamen en wachtwoorden uit te proberen:

`nxc wmi {{192.168.178.2}} {{[-u|--username]}} {{pad/naar/gebruikersnamen.txt}} {{[-p|--password]}} {{pad/naar/wachtwoorden.txt}}`

- Authenticeer via lokale authenticatie (in plaats van authenticatie bij het domein):

`nxc wmi {{192.168.178.2}} {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}} --local-auth`

- Voer de opgegeven WMI-query uit:

`nxc wmi {{192.168.178.2}} {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}} --wmi {{wmi_query}}`

- Voer het opgegeven commando uit op de doelhost:

`nxc wmi {{192.168.178.2}} {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}} -x {{commando}}`
