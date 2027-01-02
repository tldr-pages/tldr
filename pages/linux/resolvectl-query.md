# resolvectl query

> Resolve domain names, IPv4 and IPv6 addresses, and DNS resource records.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html>.

- Resolve the IPv4 and IPv6 addresses of a domain name:

`resolvectl query {{example.com}}`

- Perform a reverse DNS lookup for an IP address:

`resolvectl query {{93.184.216.34}}`

- Query a specific DNS record type (e.g., `MX`, `TXT`, `AAAA`):

`resolvectl query {{[-t|--type]}} {{MX}} {{example.com}}`

- Query a specific DNS class (e.g., `IN`, `CH`, `HS`):

`resolvectl query {{[-c|--class]}} {{IN}} {{example.com}}`

- Resolve a domain name using a specific network interface:

`resolvectl query {{[-i|--interface]}} {{eth0}} {{example.com}}`

- Resolve a domain name using a specific protocol (e.g., `dns`, `mdns`, `llmnr`):

`resolvectl query {{[-p|--protocol]}} {{dns}} {{example.com}}`
