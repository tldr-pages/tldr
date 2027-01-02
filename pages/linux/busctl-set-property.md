# busctl set-property

> Set the value of a D-Bus object property.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/busctl.html>.

- Set a property using its D-Bus signature and value(s):

`busctl set-property {{service}} {{path/to/object}} {{interface_name}} {{property_name}} {{signature}} {{value1 value2 ...}}`

- Set a property on the user bus:

`busctl set-property {{service}} {{path/to/object}} {{interface_name}} {{property_name}} {{signature}} {{value1 value2 ...}} --user`

- Set a custom timeout for the request:

`busctl set-property {{service}} {{path/to/object}} {{interface_name}} {{property_name}} {{signature}} {{value1 value2 ...}} --timeout {{5s}}`

- Set a property on a remote host over SSH:

`busctl set-property {{service}} {{path/to/object}} {{interface_name}} {{property_name}} {{signature}} {{value1 value2 ...}} {{[-H|--host]}} {{user@hostname}}`

- Set a property inside a local container:

`busctl set-property {{service}} {{path/to/object}} {{interface_name}} {{property_name}} {{signature}} {{value1 value2 ...}} {{[-M|--machine]}} {{container_name}}`
