# busctl get-property

> Retrieve the current value of one or more D-Bus object properties.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/busctl.html>.

- Get a single property value:

`busctl get-property {{service}} {{path/to/object}} {{interface_name}} {{property_name}}`

- Get multiple property values at once:

`busctl get-property {{service}} {{path/to/object}} {{interface_name}} {{property1 property2 ...}}`

- Query a property on the user bus:

`busctl get-property {{service}} {{path/to/object}} {{interface_name}} {{property_name}} --user`

- Show values in a multi-line verbose format:

`busctl get-property {{service}} {{path/to/object}} {{interface_name}} {{property_name}} --verbose`

- Output property values as JSON:

`busctl get-property {{service}} {{path/to/object}} {{interface_name}} {{property_name}} --json {{short|pretty|off}}`

- Query a property on a remote host over SSH:

`busctl get-property {{service}} {{path/to/object}} {{interface_name}} {{property_name}} {{[-H|--host]}} {{user@hostname}}`
