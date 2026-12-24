# ufw reset

> Zet de firewall terug naar de standaardstatus en schakel deze uit.
> Meer informatie: <https://manned.org/ufw>.

- Simuleer het resetten van de firewall zonder wijzigingen aan te brengen:

`sudo ufw --dry-run reset`

- Zet de firewall terug naar de standaardstatus:

`sudo ufw reset`

- Forceer de reset zonder om bevestiging te vragen:

`sudo ufw --force reset`
