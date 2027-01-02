# resolvectl log-level

> Print or change the current log level of `systemd-resolved`.
> Note: `systemd-resolved.service` must be running.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html>.

- Print the current log level:

`resolvectl log-level`

- Set the log level to a specific value:

`sudo resolvectl log-level {{emerg|alert|crit|err|warning|notice|info|debug}}`
