# tailscale serve

> Deel een lokale server, bestand of map met apparaten op je Tailscale-netwerk.
> Zie ook: `tailscale funnel`.
> Meer informatie: <https://tailscale.com/docs/reference/tailscale-cli/serve>.

- Maak een HTTP-server die op 127.0.0.1:3000 draait beschikbaar op de voorgrond:

`tailscale serve 3000`

- Maak een HTTP-server die op 127.0.0.1:3000 draait beschikbaar op de achtergrond:

`tailscale serve --bg 3000`

- Maak een lokaal bestand of een lokale map beschikbaar:

`tailscale serve /{{pad/naar/bestand_of_map}}`

- Maak een lokale server beschikbaar op een specifieke HTTPS-poort:

`tailscale serve --https {{8443}} {{localhost:3000}}`

- Stop met serveren op een specifieke HTTPS-poort:

`tailscale serve --https {{443}} off`

- Toon de huidige serve-configuratie:

`tailscale serve status`

- Toon de huidige serve-configuratie in JSON-formaat:

`tailscale serve status --json`

- Verwijder alle serve-configuratie:

`tailscale serve reset`
