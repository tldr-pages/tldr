# ufw limit

> Beperk de verbindingssnelheid zodat een IP-adres dat 6 of meer pogingen binnen 30 seconden doet, wordt geweigerd.
> Meer informatie: <https://manned.org/ufw>.

- Simuleer een regel zonder deze toe te passen:

`sudo ufw --dry-run limit {{profiel}}`

- Beperk de snelheid van een specifieke dienst via een profiel:

`sudo ufw limit {{profiel}}`

- Beperk de snelheid voor een specifieke poort en een specifiek protocol:

`sudo ufw limit {{22}}/{{tcp}}`

- Beperk de snelheid alleen vanaf een specifiek bronadres of subnet:

`sudo ufw limit from {{192.168.0.0/16}} to any port {{22}} proto {{tcp}}`

- Beperk de snelheid op een specifieke netwerkinterface:

`sudo ufw limit in on {{eth0}} to any port {{22}}`

- Verwijder een beperkingsregel:

`sudo ufw delete limit {{dienst|poort}}/{{tcp}}`
