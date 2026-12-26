# lxc exec

> Execute commands in LXD instances.
> The command runs directly without a shell, so variables and redirects are not interpreted.
> More information: <https://canonical.com/lxd/docs/latest/reference/manpages/lxc/exec/>.

- Run a command in an instance:

`lxc exec {{instance_name}} -- {{command}}`

- Run multiple commands in a shell inside an instance:

`lxc exec {{instance_name}} -- sh -c "{{command1 && command2}}"`

- Open an interactive shell in an instance:

`lxc exec {{instance_name}} -- bash`

- Run a command with an environment variable set:

`lxc exec {{instance_name}} --env {{name}}={{value}} -- {{command}}`

- Run a command as a specific user:

`lxc exec {{instance_name}} --user {{user_id}} -- {{command}}`
