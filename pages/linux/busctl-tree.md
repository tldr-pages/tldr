# busctl tree

> Show object trees of D-Bus services.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/busctl.html>.

- Show object trees of services on the system bus:

`busctl tree`

- Show the object tree of a specific service:

`busctl tree {{service}}`

- Show the object tree of a service on the user bus:

`busctl --user tree {{service}}`

- Show a flat list of object paths for a service:

`busctl --list tree {{service}}`
