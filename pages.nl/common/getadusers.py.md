# GetADUsers.py

> Haal een lijst met gebruikers op van Active Directory, inclusief attributen zoals laatste logon timestamp en e-mailadres.
> Onderdeel van de Impacket-suite.
> Meer informatie: <https://github.com/fortra/impacket>.

- Som alle Active Directory-gebruikers en hun attributen op:

`GetADUsers.py -all -dc-ip {{domain_controller_ip}} {{domein}}/{{gebruikersnaam}}:{{wachtwoord}}`

- Verkrijg informatie voor een specifieke gebruiker:

`GetADUsers.py -user {{gebruiker}} -dc-ip {{domain_controller_ip}} {{domein}}/{{gebruikersnaam}}:{{wachtwoord}}`

- Extraheer gebruikersdetails door gebruik te maken van pass-the-hash authentication:

`GetADUsers.py -all -dc-ip {{domain_controller_ip}} -hashes {{LM_Hash}}:{{NT_Hash}} {{domein}}/{{gebruikersnaam}}`

- Sla de output op in een bestand:

`GetADUsers.py -all -dc-ip {{domain_controller_ip}} {{domein}}/{{gebruikersnaam}}:{{wachtwoord}} >{{pad/naar/output.txt}}`
