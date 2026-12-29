# resolvectl dns

> Get or set per-interface DNS server configuration.
> Note: `systemd-resolved.service` must be running.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html>.

- Show configured DNS servers globally and for all network interfaces:

`resolvectl dns`

- Show configured DNS servers for a specific network interface:

`resolvectl dns {{eth0}}`

- Set one or more DNS servers for a specific network interface:

`resolvectl dns {{eth0}} {{ip_address1 ip_address2 ...}}`

- Set an IPv4 DNS server with a custom port and Server Name Indication (SNI) for a specific interface:

`resolvectl dns {{eth0}} {{ip_address}}:{{port}}#{{sni}}`

- Set an IPv6 DNS server with a custom port for a specific network interface:

`resolvectl dns {{eth0}} "[{{2001:db8::1}}]:{{port}}"`

- Clear the DNS server list for a specific network interface:

`resolvectl dns {{eth0}} ""`
