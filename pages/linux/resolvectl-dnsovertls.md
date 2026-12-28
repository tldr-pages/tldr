# resolvectl dnsovertls

> Get or set per-interface DNS-over-TLS configuration.
> Note: `systemd-resolved.service` must be running.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html>.

- Show the DNS-over-TLS setting globally and for all network interfaces:

`resolvectl dnsovertls`

- Show the DNS-over-TLS setting for a specific network interface:

`resolvectl dnsovertls {{eth0}}`

- Set the DNS-over-TLS mode for a specific network interface:

`resolvectl dnsovertls {{eth0}} {{yes|no|opportunistic}}`
