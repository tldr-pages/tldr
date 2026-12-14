# networkctl cat

> Show network configuration files.
> When called without arguments, shows `networkd.conf` and its drop-in files.
> See also: `networkctl edit`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html#cat%20FILE%7C%40DEVICE%E2%80%A6>.

- Show `networkd.conf` and its drop-in files:

`networkctl cat`

- Show the configuration files of a network interface (defaults to `:network`):

`networkctl cat @{{interface}}`

- Show a specific configuration file type for a network interface (`all` shows all types at once):

`networkctl cat @{{interface}}:{{network|link|netdev|all}}`

- Show a configuration file by name together with its drop-in files:

`networkctl cat {{filename.network}}`

- Show multiple configuration files:

`networkctl cat {{filename1.network filename2.network ...}}`

- Show configuration files without piping the output into a pager:

`networkctl cat @{{interface}} --no-pager`
