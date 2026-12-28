# docker system

> Beheer Docker-gegevens en toon systeembrede informatie.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/system/>.

- Toon het Docker-schijfgebruik:

`docker system df`

- Toon gedetailleerde informatie over het schijfgebruik:

`docker system df {{[-v|--verbose]}}`

- Verwijder ongebruikte gegevens (voeg `--volumes` toe om ook ongebruikte volumes te verwijderen):

`docker system prune`

- Verwijder ongebruikte gegevens die langer dan een bepaalde tijd geleden zijn aangemaakt:

`docker system prune --filter "until={{uren}}h{{minuten}}m"`

- Verwijder alle ongebruikte gegevens:

`docker system prune {{[-a|--all]}} --volumes`

- Toon realtime-events van de Docker-daemon:

`docker system events`

- Toon realtime-events van containers als geldige JSON Lines:

`docker system events {{[-f|--filter]}} 'type=container' --format '\{\{json .\}\}'`

- Toon systeembrede informatie:

`docker system info`
