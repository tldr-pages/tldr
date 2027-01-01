# crontab

> Plan cronjobs zodat deze volgens een tijdsinterval voor de huidige gebruiker worden uitgevoerd.
> Meer informatie: <https://manned.org/crontab>.

- Pas het crontab-bestand aan voor de huidige gebruiker:

`crontab -e`

- Pas het crontab-bestand aan voor een specifieke gebruiker:

`sudo crontab -e -u {{gebruiker}}`

- Vervang de huidige crontab met de inhoud van een opgegeven bestand:

`crontab {{pad/naar/bestand}}`

- Bekijk een lijst van bestaande cronjobs voor de huidige gebruiker:

`crontab -l`

- Verwijder alle cronjobs voor de huidige gebruiker:

`crontab -r`

- Voorbeeld cronjob die iedere dag om 10:00 draait (* betekent elke waarde):

`0 10 * * * {{commando_om_uit_te_voeren}}`

- Voorbeeld cronjob die iedere 10 minuten een commando uitvoert:

`*/10 * * * * {{commando_om_uit_te_voeren}}`

- Voorbeeld cronjob die iedere vrijdag om 02:30 een specifiek script draait:

`30 2 * * Fri /{{pad/naar/script.sh}}`
