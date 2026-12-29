# resolvectl domain

> Get or set per-interface search and route-only DNS domains.
> Note: `systemd-resolved.service` must be running.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html>.

- Show configured DNS domains globally and for all network interfaces:

`resolvectl domain`

- Show configured DNS domains for a specific network interface:

`resolvectl domain {{eth0}}`

- Set one or more search domains for a specific network interface:

`resolvectl domain {{eth0}} {{example.com example.org ...}}`

- Set a route-only domain (prefixed with `~`) for a specific network interface:

`resolvectl domain {{eth0}} "~{{example.com}}"`

- Clear the domain list for a specific network interface:

`resolvectl domain {{eth0}} ""`
