# systemctl service-log-target

> Toon of stel het logdoel van een service in.
> Werkt alleen voor services die met D-Bus geïntegreerd zijn.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#service-log-target%20SERVICE%20%5BTARGET%5D>.

- Toon het huidige logdoel van een service:

`systemctl service-log-target {{servicenaam}}`

- Stel het logdoel in op `console` (stuur logs naar `stderr`):

`systemctl service-log-target {{servicenaam}} console`

- Stel het logdoel in op `journal` (stuur logs naar `systemd-journald`):

`systemctl service-log-target {{servicenaam}} journal`

- Stel het logdoel in op `syslog` (stuur logs naar `/dev/log`):

`systemctl service-log-target {{servicenaam}} syslog`

- Laat systemd een geschikt logdoel kiezen:

`systemctl service-log-target {{servicenaam}} auto`

- Schakel alle loguitvoer uit:

`systemctl service-log-target {{servicenaam}} null`
