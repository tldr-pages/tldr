# grafana cli

> Administer Grafana.
> More information: <https://grafana.com/docs/grafana/latest/administration/cli/>.

- Install plugins:

`sudo grafana cli plugins install {{plugin_id1 plugin_id2 ...}}`

- Specify a homepath when installing a plugin:

`sudo grafana cli --homepath {{/usr/share/grafana}} plugins install {{plugin_id}}`

- Update plugins:

`sudo grafana cli plugins update {{plugin_id1 plugin_id2 ...}}`

- Remove plugins:

`sudo grafana cli plugins remove {{plugin_id1 plugin_id2 ...}}`

- List all installed plugins:

`grafana cli plugins ls`
