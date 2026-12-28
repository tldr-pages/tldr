# resolvectl

> Löst Domainnamen, IPv4- und IPv6-Adressen, DNS-Ressourceneinträge und Dienste auf.
> Notiz: `systemd-resolved.service` muss aktiv sein.
> Siehe auch: `dig`, `nslookup`, `host`.
> Weitere Informationen: <https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html>.

- Zeige die DNS-Einstellungen an:

`resolvectl`

- Löse die IPv4- und IPv6-Adressen für eine oder mehrere Domains auf:

`resolvectl query {{domain1 domain2 ...}}`

- Ermittle die Domain zu einer angegebenen IP-Adresse:

`resolvectl query {{ip_adresse}}`

- Leere alle lokalen DNS-Caches:

`resolvectl flush-caches`

- Zeige DNS-Statistiken an (Transaktionen, Cache und DNSSEC-Ergebnisse):

`resolvectl statistics`

- Frage einen MX-Eintrag einer Domain ab:

`resolvectl --legend {{no}} {{[-t|--type]}} MX query {{domain}}`

- Löse einen SRV-Eintrag auf, zum Beispiel `_xmpp-server._tcp gmail.com`:

`resolvectl service _{{dienst}}._{{protokoll}} {{name}}`

- Frage einen TLS-Schlüssel ab:

`resolvectl tlsa tcp {{domain}}:443`
