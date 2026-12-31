# apt-clone

> Kloon, maak een back-up van of herstel de pakketstatus van een systeem op basis van Debian.
> Meer informatie: <https://github.com/mvo5/apt-clone>.

- Kloon de pakketstatus van het huidige systeem naar een opgegeven map:

`apt-clone clone {{pad/naar/map}}`

- Maak een kloonbestand (`.tar.gz`) voor back-updoeleinden:

`apt-clone clone --destination {{pad/naar/backup.tar.gz}}`

- Herstel de pakketstatus uit een kloonbestand:

`apt-clone restore {{pad/naar/backup.tar.gz}}`

- Toon informatie over een kloonbestand (bijv. de release en architectuur):

`apt-clone info {{pad/naar/backup.tar.gz}}`

- Controleer of het kloonbestand op het huidige systeem hersteld kan worden:

`apt-clone restore {{pad/naar/backup.tar.gz}} --destination {{pad/naar/restore}}`
