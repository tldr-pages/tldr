# grafana cli admin

> Manage Grafana administrator commands.
> More information: <https://grafana.com/docs/grafana/latest/administration/cli/#admin-commands>.

- Reset the admin password:

`sudo grafana cli admin reset-admin-password {{new_password}}`

- Reset the password for a specific user:

`sudo grafana cli admin reset-admin-password --user-id {{user_id}} {{new_password}}`

- Reset the password using a specific Grafana home directory:

`sudo grafana cli --homepath {{path/to/grafana}} admin reset-admin-password {{new_password}}`

- Display help:

`grafana cli admin {{[-h|--help]}}`

- Display version:

`grafana cli admin {{[-v|--version]}}`
