# resolvectl nta

> Get or set per-interface DNSSEC Negative Trust Anchor (NTA) domains.
> Note: `systemd-resolved.service` must be running.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html>.

- Show configured DNSSEC NTA domains globally and for all network interfaces:

`resolvectl nta`

- Show configured DNSSEC NTA domains for a specific network interface:

`resolvectl nta {{eth0}}`

- Set one or more DNSSEC NTA domains for a specific network interface:

`resolvectl nta {{eth0}} {{example.com example.org ...}}`

- Clear the DNSSEC NTA domain list for a specific network interface:

`resolvectl nta {{eth0}} ""`
