# ufw prepend

> Voeg een firewallregel toe bovenaan de regelset.
> In tegenstelling tot `ufw insert` is hiervoor geen bestaand regelnummer nodig.
> Meer informatie: <https://manned.org/ufw>.

- Simuleer het vooraan toevoegen van een regel zonder deze toe te passen:

`sudo ufw --dry-run prepend {{regel}}`

- Weiger al het verkeer vanaf een bronadres, vóór alle bestaande regels:

`sudo ufw prepend deny from {{bronadres}}`

- Weiger al het verkeer vanaf een subnet, vóór alle bestaande regels:

`sudo ufw prepend deny from {{192.168.0.0/24}}`

- Wijs verkeer van een bronadres naar een specifieke poort af:

`sudo ufw prepend reject from {{bronadres}} to any port {{poort}}`
