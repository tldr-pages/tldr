# dns-sd

> Browse, resolve and advertise network services using Multicast DNS (Bonjour).
> More information: <https://developer.apple.com/library/archive/documentation/Networking/Conceptual/NSNetServiceProgGuide/Articles/DNSServiceDiscovery.html>.

- Browse for services of a given type (e.g. HTTP, SSH) on the local network:

`dns-sd -B {{_http._tcp}}`

- Browse for a specific service type in a specific domain:

`dns-sd -B {{_ssh._tcp}} {{local}}`

- Resolve a specific service instance to its target host and port:

`dns-sd -L {{service_name}} {{_http._tcp}} {{local}}`

- Look up the IPv4/IPv6 addresses of a host name:

`dns-sd -G {{v4}} {{hostname}}`

- Advertise (register) a service of a given type on port 8080:

`dns-sd -R {{service_name}} {{_http._tcp}} {{8080}}`
