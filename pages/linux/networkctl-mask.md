# networkctl mask

> Mask network configuration files (`.network`, `.netdev`, and `.link`).
> This creates a symlink to `/dev/null` under `/etc/` (or `/run/` with `--runtime`) that overrides the original configuration file.
> See also: `networkctl unmask`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html#mask%20FILE%E2%80%A6>.

- Mask a `.network` configuration file:

`sudo networkctl mask {{filename.network}}`

- Mask multiple configuration files:

`sudo networkctl mask {{filename1.network filename2.netdev ...}}`

- Mask a configuration file under `/run/` instead of `/etc/`:

`sudo networkctl mask {{filename.network}} --runtime`

- Mask a configuration file without reloading `systemd-networkd` or `systemd-udevd`:

`sudo networkctl mask {{filename}}.{{network|netdev|link}} --no-reload`
