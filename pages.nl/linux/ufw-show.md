# ufw show

> Toon informatie over de draaiende firewall.
> Meer informatie: <https://manned.org/ufw>.

- Toon toegevoegde regels in hetzelfde formaat als waarin ze zijn ingevoerd:

`sudo ufw show added`

- Toon luisterende poorten en de regels die erop van toepassing zijn:

`sudo ufw show listening`

- Toon alle `iptables`-ketens en -regels van de draaiende firewall:

`sudo ufw show raw`

- Toon een specifiek deel van de draaiende regelset:

`sudo ufw show {{builtins|before-rules|user-rules|after-rules|logging-rules}}`
