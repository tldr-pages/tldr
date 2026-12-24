# tailscale funnel

> Deel een lokale server op het internet met behulp van Tailscale.
> Meer informatie: <https://tailscale.com/kb/1311/tailscale-funnel>.

- Maak een lokaal bestand of een lokale map beschikbaar op de voorgrond:

`tailscale funnel /{{pad/naar/bestand_of_map}}`

- Maak een HTTP-server die op 127.0.0.1:3000 draait beschikbaar op de voorgrond:

`tailscale funnel 3000`

- Maak een HTTP-server die op 127.0.0.1:3000 draait beschikbaar op de achtergrond:

`tailscale funnel --bg 3000`

- Maak een HTTPS-server met ongeldige of zelfondertekende certificaten beschikbaar op <https://localhost:8443>:

`tailscale funnel https+insecure://localhost:8443`

- Toon de huidige configuratie:

`tailscale funnel status`

- Toon de huidige configuratie in JSON-formaat:

`tailscale funnel status --json`

- Zet de huidige configuratie terug:

`tailscale funnel reset`
