# tailscale file

> Verstuur bestanden tussen verbonden apparaten op een Tailscale-netwerk.
> Het ondersteunt momenteel niet het versturen van bestanden naar apparaten van andere gebruikers, zelfs niet binnen hetzelfde Tailscale-netwerk.
> Meer informatie: <https://tailscale.com/kb/1106/taildrop>.

- Verstuur een bestand naar een specifieke node:

`tailscale file cp {{pad/naar/bestand}} {{hostnaam|ip}}:`

- Sla bestanden die naar de huidige node zijn verstuurd op in een specifieke map:

`tailscale file get {{pad/naar/map}}`
