# tailscale up

> Verbind de client met het Tailscale-netwerk.
> Alle hier beschreven opties kunnen later worden gewijzigd met `tailscale set --optie argument`. Gebruik `--optie=false` om opties uit te schakelen die geen argumenten vereisen.
> Opmerking: Voer `sudo tailscale set --operator $USER` uit om de huidige gebruiker toe te staan deze opdrachten uit te voeren.
> Meer informatie: <https://tailscale.com/kb/1080/cli/#up>.

- Verbind met Tailscale:

`tailscale up`

- Verbind en bied de huidige machine aan als exit-node voor internetverkeer:

`tailscale up --advertise-exit-node`

- Verbind en gebruik een specifieke node voor internetverkeer:

`tailscale up --exit-node {{exit_node_ip}}`

- Verbind en blokkeer inkomende verbindingen naar de huidige node:

`tailscale up --shields-up`

- Verbind en accepteer geen DNS-configuratie vanuit het beheerpaneel (standaard `true`):

`tailscale up --accept-dns=false`

- Verbind en configureer Tailscale als subnetrouter:

`tailscale up --advertise-routes {{10.0.0.0/24,10.0.1.0/24,...}}`

- Verbind en accepteer subnetroutes van Tailscale:

`tailscale up --accept-routes`

- Zet niet-opgegeven instellingen terug naar hun standaardwaarden en verbind:

`tailscale up --reset`
