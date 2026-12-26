# busctl emit

> Emit a D-Bus signal.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/busctl.html>.

- Emit a signal with no arguments:

`busctl emit {{path/to/object}} {{interface_name}} {{signal_name}}`

- Emit a signal with typed arguments using a D-Bus signature:

`busctl emit {{path/to/object}} {{interface_name}} {{signal_name}} {{signature}} {{value1 value2 ...}}`

- Emit a signal on the user bus:

`busctl emit {{path/to/object}} {{interface_name}} {{signal_name}} --user`

- Send a signal to a specific destination service:

`busctl emit {{path/to/object}} {{interface_name}} {{signal_name}} --destination {{service}}`

- Avoid auto-starting the destination service if it is not running:

`busctl emit {{path/to/object}} {{interface_name}} {{signal_name}} --destination {{service}} --auto-start no`
