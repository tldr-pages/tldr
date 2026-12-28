# resolvectl revert

> Revert all per-interface DNS configuration settings to their defaults.
> Note: `systemd-resolved.service` must be running.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html>.

- Revert per-interface DNS settings for a specific interface by name:

`resolvectl revert {{eth0}}`

- Revert per-interface DNS settings for a specific interface by index:

`resolvectl revert {{2}}`
