# nxc mssql

> Voer pentests uit op Microsoft SQL-servers en buit ze uit.
> Meer informatie: <https://www.netexec.wiki/mssql-protocol/mssql-passwordspray>.

- Zoek naar geldige inloggegevens door elke combinatie uit de opgegeven lijsten met gebruikersnamen en wachtwoorden uit te proberen:

`nxc mssql {{192.168.178.2}} {{[-u|--username]}} {{pad/naar/gebruikersnamen.txt}} {{[-p|--password]}} {{pad/naar/wachtwoorden.txt}}`

- Voer de opgegeven SQL-query uit op de doelserver:

`nxc mssql {{192.168.178.2}} {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}} {{[-q|--query]}} '{{SELECT * FROM sys.databases;}}'`

- Voer het opgegeven shellcommando uit op de doelserver via MSSQL:

`nxc mssql {{192.168.178.2}} {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}} -x {{whoami}}`

- Voer het opgegeven PowerShell-commando uit op de doelserver via MSSQL zonder uitvoer op te halen:

`nxc mssql {{192.168.178.2}} {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}} -X {{whoami}} --no-output`

- Download een extern bestand van de doelserver en sla het op op de opgegeven locatie:

`nxc mssql {{192.168.178.2}} {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}} --get-file {{C:\pad\naar\extern_bestand}} {{pad/naar/lokaal_bestand}}`

- Upload een lokaal bestand naar de opgegeven locatie op de doelserver:

`nxc mssql {{192.168.178.2}} {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}} --put-file {{pad/naar/lokaal_bestand}} {{C:\pad\naar\extern_bestand}}`
