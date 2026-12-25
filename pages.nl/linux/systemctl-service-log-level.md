# systemctl service-log-level

> Toon of stel het runtime-logniveau van een service in via D-Bus.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#service-log-level%20SERVICE%20%5BLEVEL%5D>.

- Toon het huidige logniveau van een service:

`systemctl service-log-level {{servicenaam}}`

- Stel het logniveau van een service in (de niveaunaam kan worden vervangen door een getal van 0 tot 7):

`systemctl service-log-level {{servicenaam}} {{emerg|alert|crit|err|warning|notice|info|debug}}`
