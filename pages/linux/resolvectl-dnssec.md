# resolvectl dnssec

> Get or set per-interface DNSSEC validation configuration.
> Note: `systemd-resolved.service` must be running.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html>.

- Show the DNSSEC setting globally and for all network interfaces:

`resolvectl dnssec`

- Show the DNSSEC setting for a specific network interface:

`resolvectl dnssec {{eth0}}`

- Set the DNSSEC mode for a specific network interface:

`resolvectl dnssec {{eth0}} {{yes|no|allow-downgrade}}`
