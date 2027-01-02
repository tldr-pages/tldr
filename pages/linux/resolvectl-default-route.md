# resolvectl default-route

> Get or set whether a network interface is used as a default route for DNS lookups.
> Note: `systemd-resolved.service` must be running.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html>.

- Show the default-route DNS setting globally and for all network interfaces:

`resolvectl default-route`

- Show the default-route DNS setting for a specific network interface:

`resolvectl default-route {{eth0}}`

- Configure whether a specific network interface is used as a default DNS route:

`resolvectl default-route {{eth0}} {{yes|no}}`
