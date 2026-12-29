# apt update

> Download pakketinformatie van de geconfigureerde bronnen voor op Debian gebaseerde distributies.
> Meer informatie: <https://manned.org/apt.8>.

- Werk de lijst van beschikbare pakketten en versies bij:

`sudo apt update`

- Werk pakketlijsten bij in stille modus, zonder voortgangsuitvoer:

`sudo apt update {{[-q|--quiet]}}`

- Werk pakketlijsten bij met een specifiek configuratiebestand:

`sudo apt update {{[-c|--config-file]}} {{pad/naar/bestand.conf}}`

- Toon de URI's van de pakketlijsten zonder ze te downloaden:

`apt update --print-uris`
