# networkctl mask

> Mask the network configuration files of one or more interfaces, so systemd-networkd no longer applies them.
> See also: `networkctl unmask`, `networkctl`.
> > More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html>.

- Mask the configuration of a specific interface:

`sudo networkctl mask {{interface}}`
