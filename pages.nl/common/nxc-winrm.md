# nxc winrm

> Voer pentests uit op Windows Remote Management (winrm) en buit het uit.
> Meer informatie: <https://www.netexec.wiki/winrm-protocol/password-spraying>.

- Zoek naar geldige inloggegevens door elke combinatie uit de opgegeven lijsten met gebruikersnamen en wachtwoorden uit te proberen:

`nxc winrm {{192.168.178.2}} {{[-u|--username]}} {{pad/naar/gebruikersnamen.txt}} {{[-p|--password]}} {{pad/naar/wachtwoorden.txt}}`

- Geef het domein op waarbij moet worden geauthenticeerd (voorkomt een eerste SMB-verbinding):

`nxc winrm {{192.168.178.2}} {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}} -d {{domeinnaam}}`

- Voer het opgegeven commando uit op de host:

`nxc winrm {{192.168.178.2}} {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}} -x {{whoami}}`

- Voer het opgegeven PowerShell-commando uit op de host als beheerder met LAPS:

`nxc winrm {{192.168.178.2}} {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}} --laps -X {{whoami}}`
