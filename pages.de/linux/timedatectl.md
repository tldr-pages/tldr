# timedatectl

> Steuert die Systemzeit und das Datum.
> Weitere Informationen: <https://www.freedesktop.org/software/systemd/man/latest/timedatectl.html>.

- Zeige die aktuelle Systemuhrzeit an:

`timedatectl`

- Setze die lokale Zeit der Systemuhr direkt:

`timedatectl set-time "{{yyyy-MM-dd hh:mm:ss}}"`

- Liste verfügbare Zeitzonen auf:

`timedatectl list-timezones`

- Setze die Systemzeitzone:

`timedatectl set-timezone {{zeitzone}}`

- Aktiviere die Synchronisation über das Network Time Protocol (NTP):

`timedatectl set-ntp on`

- Zeige Informationen zur Zeitsynchronisation an (nur verfügbar bei Verwendung von `systemd-timesyncd`):

`timedatectl timesync-status`

- Ändere den Zeitstandard der Hardware-Uhr auf lokale Zeit:

`timedatectl set-local-rtc 1`
