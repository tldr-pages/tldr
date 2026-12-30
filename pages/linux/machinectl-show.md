# machinectl show

> Show properties of virtual machines, containers, or the machine manager.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/machinectl.html#show%20%5BNAME%E2%80%A6%5D>.

- Show the properties of the machine manager:

`machinectl show`

- Show the properties of a machine:

`machinectl show {{machine_name}}`

- Show all properties, including empty ones:

`machinectl show {{machine_name}} --all`

- Show a specific property of a machine:

`machinectl show {{machine_name}} --property={{property_name}}`

- Show only the value of a specific property:

`machinectl show {{machine_name}} --property={{property_name}} --value`
