# networkctl unmask

> Unmask network configuration files (`.network`, `.netdev`, and `.link`).
> This reverts the effect of `networkctl mask` by removing the matching symlink to `/dev/null` under `/etc/` or `/run/`.
> See also: `networkctl mask`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html#unmask%20FILE%E2%80%A6>.

- Unmask a `.network` configuration file:

`sudo networkctl unmask {{filename.network}}`

- Unmask multiple configuration files:

`sudo networkctl unmask {{filename1.network filename2.netdev ...}}`

- Unmask a configuration file without reloading `systemd-networkd` or `systemd-udevd`:

`sudo networkctl unmask {{filename}}.{{network|netdev|link}} --no-reload`
