# grafana cli

> Beheer Grafana.
> Meer informatie: <https://grafana.com/docs/grafana/latest/administration/cli/>.

- Installeer plugins:

`sudo grafana cli plugins install {{plugin_id1 plugin_id2 ...}}`

- Geef een homepad op bij het installeren van een plugin:

`sudo grafana cli --homepath {{/usr/share/grafana}} plugins install {{plugin_id}}`

- Werk plugins bij:

`sudo grafana cli plugins update {{plugin_id1 plugin_id2 ...}}`

- Verwijder plugins:

`sudo grafana cli plugins remove {{plugin_id1 plugin_id2 ...}}`

- Toon alle geïnstalleerde plugins:

`grafana cli plugins ls`
