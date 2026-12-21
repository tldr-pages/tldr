# networkctl renew

> Renew dynamic configurations, e.g. addresses received from a DHCP server, for one or more network interfaces.
> See also: `networkctl`, `networkctl forcerenew`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html>.

- Renew the dynamic configuration of a specific interface:

`sudo networkctl renew {{interface}}`

- Renew the dynamic configuration of several interfaces at once:

`sudo networkctl renew {{interface1 interface2 ...}}`
