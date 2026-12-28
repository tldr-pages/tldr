# networkctl

> Fragt den Status von Netzwerkverbindungen ab.
> Verwaltet die Netzwerkkonfiguration mit `systemd-networkd`.
> Weitere Informationen: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html>.

- Liste vorhandene Netzwerkverbindungen mit ihrem Status auf:

`networkctl`

- Zeige einen allgemeinen Netzwerkstatus an:

`networkctl status`

- Aktiviere Netzwerkgeräte:

`sudo networkctl up {{schnittstelle1 schnittstelle2 ...}}`

- Deaktiviere Netzwerkgeräte:

`sudo networkctl down {{schnittstelle1 schnittstelle2 ...}}`

- Erneuere dynamische Konfigurationen (z. B. von einem DHCP-Server erhaltene IP-Adressen):

`sudo networkctl renew {{schnittstelle1 schnittstelle2 ...}}`

- Lade Konfigurationsdateien neu (`.netdev` und `.network`):

`sudo networkctl reload`

- Konfiguriere Netzwerkschnittstellen neu (nach dem Bearbeiten der Konfiguration muss zuerst `networkctl reload` aufgerufen werden):

`sudo networkctl reconfigure {{schnittstelle1 schnittstelle2 ...}}`
