# ufw insert

> Voeg een firewallregel in op een specifieke positie in de regelset.
> De positie moet een bestaand regelnummer zijn, zoals getoond door `ufw status numbered`.
> Meer informatie: <https://manned.org/ufw>.

- Simuleer het invoegen van een regel zonder deze toe te passen:

`sudo ufw --dry-run insert {{nummer}} {{regel}}`

- Voeg een regel die verkeer vanaf een bronadres weigert bovenaan de regelset in:

`sudo ufw insert 1 deny from {{bronadres}}`

- Voeg een regel die verkeer voor een protocol op een poort toestaat in op een specifieke positie:

`sudo ufw insert {{nummer}} allow {{poort}}/{{protocol}}`

- Voeg een regel die verkeer van een subnet naar een poort afwijst in:

`sudo ufw insert {{nummer}} reject from {{192.168.0.0/24}} to any port {{poort}}`

- Voeg een snelheidsbeperkende regel in op een specifieke positie:

`sudo ufw insert {{nummer}} limit {{22}}/{{tcp}}`
