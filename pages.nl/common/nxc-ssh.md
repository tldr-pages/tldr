# nxc ssh

> Voer pentests uit op SSH-servers en buit ze uit.
> Zie ook: `hydra`.
> Meer informatie: <https://www.netexec.wiki/ssh-protocol/password-spraying>.

- Probeer het opgegeven wachtwoord bij een lijst met gebruikersnamen op het opgegeven doel (password spraying):

`nxc ssh {{192.168.178.2}} {{[-u|--username]}} {{pad/naar/gebruikersnamen.txt}} {{[-p|--password]}} {{wachtwoord}}`

- Zoek naar geldige inloggegevens door elke combinatie uit de opgegeven lijsten met gebruikersnamen en wachtwoorden uit te proberen:

`nxc ssh {{192.168.178.2}} {{[-u|--username]}} {{pad/naar/gebruikersnamen.txt}} {{[-p|--password]}} {{pad/naar/wachtwoorden.txt}}`

- Gebruik de opgegeven privésleutel voor authenticatie, met het opgegeven wachtwoord als wachtwoordzin van de sleutel:

`nxc ssh {{192.186.178.2}} {{[-u|--username]}} {{pad/naar/gebruikersnamen.txt}} {{[-p|--password]}} {{wachtwoord}} --key-file {{pad/naar/id_rsa}}`

- Probeer een combinatie van gebruikersnaam en wachtwoord op een aantal doelen:

`nxc ssh {{192.168.178.0/24}} {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}}`

- Controleer op `sudo`-rechten bij een geslaagde login:

`nxc ssh {{192.168.178.2}} {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{pad/naar/wachtwoorden.txt}} --sudo-check`
