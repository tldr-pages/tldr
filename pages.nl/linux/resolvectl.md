# resolvectl

> Resolve domeinnamen, IPv4- en IPv6-adressen, DNS resource records en services.
> Opmerking: `systemd-resolved.service` moet actief zijn.
> Zie ook: `dig`, `nslookup`, `host`.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html>.

- Toon DNS-instellingen:

`resolvectl`

- Resolve de IPv4- en IPv6-adressen voor een of meerdere domeinen:

`resolvectl query {{domein1 domein2 ...}}`

- Verkrijg het domein van een gespecificeerd IP-adres:

`resolvectl query {{ip_adres}}`

- Flush alle lokale DNS-caches:

`resolvectl flush-caches`

- Toon DNS-statistieken (transacties, cache en DNSSEC-oordelen):

`resolvectl statistics`

- Verkrijg een MX-record van een domein:

`resolvectl --legend {{no}} {{[-t|--type]}} MX query {{domein}}`

- Resolve een SRV-record, bijvoorbeeld `_xmpp-server._tcp gmail.com`:

`resolvectl service _{{service}}._{{protocol}} {{naam}}`

- Verkrijg een TLS-sleutel:

`resolvectl tlsa tcp {{domein}}:443`
