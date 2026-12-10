# nxc ftp

> Voer pentests uit op FTP-servers en buit ze uit.
> Meer informatie: <https://www.netexec.wiki/ftp-protocol/password-spraying>.

- Zoek naar geldige inloggegevens door elke combinatie uit de opgegeven lijsten met gebruikersnamen en wachtwoorden uit te proberen:

`nxc ftp {{192.168.178.2}} {{[-u|--username]}} {{pad/naar/gebruikersnamen.txt}} {{[-p|--password]}} {{pad/naar/wachtwoorden.txt}}`

- Blijf zoeken naar geldige inloggegevens, ook nadat geldige inloggegevens zijn gevonden:

`nxc ftp {{192.168.178.2}} {{[-u|--username]}} {{pad/naar/gebruikersnamen.txt}} {{[-p|--password]}} {{pad/naar/wachtwoorden.txt}} --continue-on-success`

- Toon de mapinhoud op elke FTP-server waarop de opgegeven inloggegevens geldig zijn:

`nxc ftp {{192.168.178.0/24}} {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}} --ls`

- Download het opgegeven bestand van de doelserver:

`nxc ftp {{192.168.178.2}} {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}} --get {{pad/naar/bestand}}`

- Upload het opgegeven bestand naar de doelserver op de opgegeven locatie:

`nxc ftp {{192.168.178.2}} {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}} --put {{pad/naar/lokaal_bestand}} {{pad/naar/externe_locatie}}`
