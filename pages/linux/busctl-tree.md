# busctl tree

> Show an object tree of one or more D-Bus services.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/busctl.html>.

- Show the object tree of all services on the system bus:

`busctl tree`

- Show the object tree of one or more specific services:

`busctl tree {{service1 service2 ...}}`

- Show the object tree of services on the user bus:

`busctl tree --user {{service1 service2 ...}}`

- List only object paths without tree formatting:

`busctl tree --list {{service}}`

- Inspect a service on a remote host over SSH:

`busctl tree {{[-H|--host]}} {{user@hostname}} {{service}}`
