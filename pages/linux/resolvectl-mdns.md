# resolvectl mdns

> Get or set per-interface Multicast DNS (mDNS) configuration.
> Note: `systemd-resolved.service` must be running.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html>.

- Show the Multicast DNS setting globally and for all network interfaces:

`resolvectl mdns`

- Show the Multicast DNS setting for a specific network interface:

`resolvectl mdns {{eth0}}`

- Set the Multicast DNS mode for a specific network interface:

`resolvectl mdns {{eth0}} {{yes|no|resolve}}`
