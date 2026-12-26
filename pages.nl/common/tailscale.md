# tailscale

> Een privé WireGuard-netwerkdienst.
> Sommige subopdrachten zoals `up` hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://tailscale.com/kb/1080/cli>.

- Sta de huidige gebruiker toe om de Tailscale-daemon te bedienen:

`sudo tailscale set --operator $USER`

- Beheer de verbinding met Tailscale (verbinden, verbinding verbreken, status controleren):

`tailscale {{up|down|status}}`

- Bied de huidige machine aan als exit-node voor internetverkeer:

`tailscale set --advertise-exit-node`

- Gebruik een specifieke exit-node voor internetverkeer:

`tailscale set --exit-node {{ip_adres|hostnaam}}`

- Ping een peer-node op de Tailscale-laag en toon welke route voor elk antwoord is genomen:

`tailscale ping {{ip_adres|hostnaam}}`

- Analyseer de lokale netwerkomstandigheden en toon het resultaat:

`tailscale netcheck`

- Start een webserver om de Tailscale-daemon te beheren:

`tailscale web`

- Toon een deelbare identificatie om problemen te helpen diagnosticeren:

`tailscale bugreport`
