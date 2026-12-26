# nxc vnc

> Voer pentests uit op VNC-servers en buit ze uit.
> Meer informatie: <https://www.netexec.wiki/getting-started/selecting-and-using-a-protocol>.

- Zoek naar geldige inloggegevens door elke combinatie uit de opgegeven lijsten met gebruikersnamen en wachtwoorden uit te proberen:

`nxc vnc {{192.168.178.2}} {{[-u|--username]}} {{pad/naar/gebruikersnamen.txt}} {{[-p|--password]}} {{pad/naar/wachtwoorden.txt}}`

- Omzeil snelheidsbeperking via VNC-sleep:

`nxc vnc {{192.168.178.2}} {{[-u|--username]}} {{pad/naar/gebruikersnamen.txt}} {{[-p|--password]}} {{pad/naar/wachtwoorden.txt}} --vnc-sleep {{10}}`

- Maak een schermafbeelding op het externe systeem na het wachten van de opgegeven tijd:

`nxc vnc {{192.168.178.2}} {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}} --screenshot --screentime {{10}}`
