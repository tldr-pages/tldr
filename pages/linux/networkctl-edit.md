# networkctl edit

> Edit network configuration files (`.network`, `.netdev`, and `.link`).
> Creates a new file under `/etc/` or `/run/` if none exists and reloads `systemd-networkd` or `systemd-udevd` afterwards unless `--no-reload` is specified.
> See also: `networkctl cat`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html#edit%20FILE%7C%40DEVICE%E2%80%A6>.

- Edit the `.network` configuration file of a network interface (defaults to `:network`):

`sudo networkctl edit @{{interface}}`

- Edit a specific configuration file type (`:network`, `:link`, or `:netdev`) for a network interface:

`sudo networkctl edit @{{interface}}:{{network|link|netdev}}`

- Edit a configuration file by name (a new file is created under `/etc/` if it does not exist):

`sudo networkctl edit {{filename.network}}`

- Edit a drop-in file for the configuration of a network interface (the `.conf` suffix is appended if omitted):

`sudo networkctl edit @{{interface}} --drop-in {{name}}`

- Edit a runtime configuration file under `/run/` instead of `/etc/`:

`sudo networkctl edit {{filename.network}} --runtime`

- Edit a configuration file without reloading `systemd-networkd` or `systemd-udevd`:

`sudo networkctl edit {{filename.network}} --no-reload`

- Replace the contents of a configuration file with the contents of `stdin` (without `--drop-in`, exactly one file must be specified):

`sudo networkctl edit {{filename.network}} --stdin <{{path/to/file.network}}`

- Replace the contents of a drop-in file with the contents of `stdin`:

`sudo networkctl edit @{{interface}} --stdin --drop-in {{name}} <{{path/to/file.conf}}`
