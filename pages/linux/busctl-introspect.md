# busctl introspect

> Show interfaces, methods, properties, and signals of a D-Bus object.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/busctl.html>.

- Introspect an object on a service:

`busctl introspect {{service}} {{path/to/object}}`

- Introspect an object on the user bus:

`busctl introspect --user {{service}} {{path/to/object}}`

- Filter output to a specific interface:

`busctl introspect {{service}} {{path/to/object}} {{interface_name}}`

- Output the raw XML introspection data:

`busctl introspect {{[-x|--xml-interface]}} {{service}} {{path/to/object}}`

- Print output without a pager:

`busctl introspect --no-pager {{service}} {{path/to/object}}`
