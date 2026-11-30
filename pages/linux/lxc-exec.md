# lxc exec

> Execute commands in LXD instances.
> The command runs directly without a shell, so variables and redirects are not interpreted.
> More information: <https://canonical.com/lxd/docs/latest/reference/manpages/lxc/exec/>.

- Run a command in an instance:

`sudo lxc exec {{instance_name}} -- {{command}}`

- Run multiple commands in a shell inside an instance:

`sudo lxc exec {{instance_name}} -- sh -c "{{command1 && command2}}"`

- Open a login shell in an instance:

`sudo lxc exec {{instance_name}} -- su -l`

- Run a command with an environment variable set:

`sudo lxc exec {{instance_name}} --env {{name}}={{value}} -- {{command}}`

- Run a command as a specific user:

`sudo lxc exec {{instance_name}} --user {{user_id}} -- {{command}}`
