# tailscale ssh

> Maak via SSH verbinding met een Tailscale-machine (alleen Linux).
> Meer informatie: <https://tailscale.com/kb/1193/tailscale-ssh>.

- Adverteer/schakel SSH uit op de host:

`tailscale up --ssh={{true|false}}`

- Maak via SSH verbinding met een specifieke host waarop Tailscale-SSH is ingeschakeld:

`tailscale ssh {{gebruikersnaam}}@{{host}}`
