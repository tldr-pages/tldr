# nxc rdp

> Voer pentests uit op RDP-servers en buit ze uit.
> Meer informatie: <https://www.netexec.wiki/rdp-protocol/password-spraying>.

- Zoek naar geldige inloggegevens door elke combinatie uit de opgegeven lijsten met gebruikersnamen en wachtwoorden uit te proberen:

`nxc rdp {{192.168.178.2}} {{[-u|--username]}} {{pad/naar/gebruikersnamen.txt}} {{[-p|--password]}} {{pad/naar/wachtwoorden.txt}}`

- Maak een schermafbeelding na het wachten op het opgegeven aantal seconden:

`nxc rdp {{192.168.178.2}} {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}} --screenshot --screentime {{10}}`

- Maak een schermafbeelding in de opgegeven resolutie:

`nxc rdp {{192.168.178.2}} {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}} --screenshot --res {{1024x768}}`

- Maak een schermafbeelding van het RDP-inlogscherm als Network Level Authentication is uitgeschakeld:

`nxc rdp {{192.168.178.2}} {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}} --nla-screenshot`
