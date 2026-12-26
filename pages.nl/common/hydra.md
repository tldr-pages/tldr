# hydra

> Online tool om wachtwoorden te raden.
> Ondersteunde protocollen zijn onder andere FTP, HTTP(S), SMTP, SNMP, XMPP, SSH en meer.
> Meer informatie: <https://manned.org/hydra>.

- Start de wizard van Hydra:

`hydra-wizard`

- Raad SSH-inloggegevens met een opgegeven gebruikersnaam en een lijst met wachtwoorden:

`hydra -l {{gebruikersnaam}} -P {{pad/naar/woordenlijst.txt}} {{ip-adres_host}} {{ssh}}`

- Raad HTTPS-webformulier-inloggegevens met twee specifieke lijsten met gebruikersnamen en wachtwoorden ("https_post_verzoek" kan bijvoorbeeld zijn "username=^USER^&password=^PASS^"):

`hydra -L {{pad/naar/gebruikersnamen.txt}} -P {{pad/naar/woordenlijst.txt}} {{ip-adres_host}} {{https-post-form}} "{{url_zonder_host}}:{{https_post_verzoek}}:{{inloggen_mislukt_tekst}}"`

- Raad FTP-inloggegevens met lijsten met gebruikersnamen en wachtwoorden en geef het aantal threads op:

`hydra -L {{pad/naar/gebruikersnamen.txt}} -P {{pad/naar/woordenlijst.txt}} -t {{aantal_taken}} {{ip-adres_host}} {{ftp}}`

- Raad MySQL-inloggegevens met een gebruikersnaam en een lijst met wachtwoorden en stop zodra een combinatie van gebruikersnaam en wachtwoord is gevonden:

`hydra -l {{gebruikersnaam}} -P {{pad/naar/woordenlijst.txt}} -f {{ip-adres_host}} {{mysql}}`

- Raad RDP-inloggegevens met een gebruikersnaam en een lijst met wachtwoorden en toon elke poging:

`hydra -l {{gebruikersnaam}} -P {{pad/naar/woordenlijst.txt}} -V {{rdp://ip-adres_host}}`

- Raad IMAP-inloggegevens op een reeks hosts met een lijst van door dubbele punten gescheiden combinaties van gebruikersnaam en wachtwoord:

`hydra -C {{pad/naar/gebruikersnaam_wachtwoord_paren.txt}} {{imap://hostbereik_cidr}}`

- Raad POP3-inloggegevens op een lijst met hosts met lijsten met gebruikersnamen en wachtwoorden en stop zodra een combinatie van gebruikersnaam en wachtwoord is gevonden:

`hydra -L {{pad/naar/gebruikersnamen.txt}} -P {{pad/naar/woordenlijst.txt}} -M {{pad/naar/hosts.txt}} -F {{pop3}}`
