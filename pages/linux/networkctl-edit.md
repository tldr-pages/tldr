# networkctl edit

> Edit the network configuration file of a network interface using systemd-networkd.
> See also: `networkctl cat`, `networkctl`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html>.

- Edit the `.network` configuration files of a specific interface:

`sudo networkctl edit {{interface}}`

- Create a new `.network` configuration file for an interface that has none:

`sudo networkctl edit --drop-in {{interface}}`
