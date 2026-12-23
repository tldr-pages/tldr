# grafana cli admin

> Beheer de beheerderscommando's van Grafana.
> Meer informatie: <https://grafana.com/docs/grafana/latest/administration/cli/#admin-commands>.

- Reset het beheerderswachtwoord:

`sudo grafana cli admin reset-admin-password {{nieuw_wachtwoord}}`

- Reset het wachtwoord van een specifieke gebruiker:

`sudo grafana cli admin reset-admin-password --user-id {{gebruiker_id}} {{nieuw_wachtwoord}}`

- Reset het wachtwoord met een specifieke Grafana-homemap:

`sudo grafana cli --homepath {{pad/naar/grafana}} admin reset-admin-password {{nieuw_wachtwoord}}`

- Toon help:

`grafana cli admin {{[-h|--help]}}`
