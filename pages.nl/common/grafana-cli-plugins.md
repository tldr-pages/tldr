# grafana cli plugins

> Beheer plugins voor Grafana.
> Meer informatie: <https://grafana.com/docs/grafana/latest/administration/cli/#plugins-commands>.

- Toon geïnstalleerde plugins (exclusief kernplugins):

`grafana cli plugins ls`

- Toon alle beschikbare plugins uit de externe repository:

`grafana cli plugins list-remote`

- Toon de beschikbare versies van een specifieke plugin:

`grafana cli plugins list-versions {{plugin_id}}`

- Installeer de nieuwste versie van een plugin:

`sudo grafana cli plugins install {{plugin_id}}`

- Installeer een specifieke versie van een plugin:

`sudo grafana cli plugins install {{plugin_id}} {{versie}}`

- Werk alle geïnstalleerde plugins bij:

`sudo grafana cli plugins update-all`

- Werk een specifieke plugin bij:

`sudo grafana cli plugins update {{plugin_id}}`

- Verwijder een specifieke plugin:

`sudo grafana cli plugins remove {{plugin_id}}`
