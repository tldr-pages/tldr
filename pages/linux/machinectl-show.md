# machinectl show

> Show properties of one or more virtual machines or containers as key-value pairs.
> See also: `machinectl status`, `machinectl`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/machinectl.html>.

- Show all properties of a specific machine:

`machinectl show {{machine_name}}`

- Show only specific properties of a machine:

`machinectl show {{machine_name}} --property {{Leader}} --value`
