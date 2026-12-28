# resolvectl llmnr

> Get or set per-interface Link-Local Multicast Name Resolution (LLMNR) configuration.
> Note: `systemd-resolved.service` must be running.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html>.

- Show the LLMNR setting globally and for all network interfaces:

`resolvectl llmnr`

- Show the LLMNR setting for a specific network interface:

`resolvectl llmnr {{eth0}}`

- Set the LLMNR mode for a specific network interface:

`resolvectl llmnr {{eth0}} {{yes|no|resolve}}`
