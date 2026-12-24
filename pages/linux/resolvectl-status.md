# resolvectl status

> Display the current DNS settings.
> Note: `systemd-resolved.service` must be running.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html>.

- Show global DNS settings and settings for all network interfaces:

`resolvectl status`

- Show DNS settings for a specific interface by name:

`resolvectl status {{eth0}}`

- Show DNS settings for a specific interface by index:

`resolvectl status {{2}}`
