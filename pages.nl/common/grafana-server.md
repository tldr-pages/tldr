# grafana server

> Start de Grafana-webserver.
> Voer dit uit vanuit de Grafana-installatiemap, of geef `--homepath` op.
> Zie ook: `grafana`, `grafana cli`.
> Meer informatie: <https://grafana.com/docs/grafana/latest/setup-grafana/start-restart-grafana/>.

- Start de Grafana-server:

`grafana server`

- Start met een specifiek configuratiebestand:

`grafana server --config {{pad/naar/grafana.ini}}`

- Start met een specifiek homepad (standaard de werkmap):

`grafana server --homepath {{pad/naar/grafana}}`

- Schrijf het proces-ID van de server naar een bestand:

`grafana server --pidfile {{pad/naar/bestand.pid}}`

- Overschrijf configuratieopties:

`grafana server --configOverrides {{cfg:default.paths.log=path/to/logfile}}`

- Toon de huidige versie samen met alle versies van afhankelijkheden:

`grafana server --vv`
