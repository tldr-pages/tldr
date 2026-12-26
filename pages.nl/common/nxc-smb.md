# nxc smb

> Voer pentests uit op SMB-servers en buit ze uit.
> Meer informatie: <https://www.netexec.wiki/smb-protocol/generate-hosts-file>.

- Zoek naar geldige domeininloggegevens door elke combinatie uit de opgegeven lijsten met gebruikersnamen en wachtwoorden uit te proberen:

`nxc smb {{192.168.178.2}} {{[-u|--username]}} {{pad/naar/gebruikersnamen.txt}} {{[-p|--password]}} {{pad/naar/wachtwoorden.txt}}`

- Zoek naar geldige inloggegevens voor lokale accounts in plaats van domeinaccounts:

`nxc smb {{192.168.178.2}} {{[-u|--username]}} {{pad/naar/gebruikersnamen.txt}} {{[-p|--password]}} {{pad/naar/wachtwoorden.txt}} --local-auth`

- Inventariseer SMB-shares en de toegangsrechten van de opgegeven gebruikers daarop op de doelhosts:

`nxc smb {{192.168.178.0/24}} {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}} --shares`

- Inventariseer netwerkinterfaces op de doelhosts, met authenticatie via pass-the-hash:

`nxc smb {{192.168.178.30-45}} {{[-u|--username]}} {{gebruikersnaam}} {{[-H|--hash]}} {{NTLM_hash}} --interfaces`

- Scan de doelhosts op veelvoorkomende kwetsbaarheden:

`nxc smb {{pad/naar/doelenlijst.txt}} {{[-u|--username]}} '' {{[-p|--password]}} '' {{[-M|--module]}} zerologon {{[-M|--module]}} petitpotam`

- Probeer een commando uit te voeren op de doelhosts:

`nxc smb {{192.168.178.2}} {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}} -x {{commando}}`
