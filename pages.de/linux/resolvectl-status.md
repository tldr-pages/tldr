# resolvectl status

> Zeigt die aktuellen DNS-Einstellungen an.
> Notiz: `systemd-resolved.service` muss aktiv sein.
> Weitere Informationen: <https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html>.

- Zeige globale DNS-Einstellungen und Einstellungen für alle Netzwerkschnittstellen an:

`resolvectl status`

- Zeige DNS-Einstellungen für eine bestimmte Schnittstelle anhand ihres Namens an:

`resolvectl status {{eth0}}`

- Zeige DNS-Einstellungen für eine bestimmte Schnittstelle anhand ihres Index an:

`resolvectl status {{2}}`
