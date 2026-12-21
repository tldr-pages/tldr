# networkctl forcerenew

> Trigger a DHCP forcerenew on one or more network interfaces, asking connected clients to renew their leases.
> See also: `networkctl`, `networkctl renew`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html>.

- Send a DHCP FORCERENEW on a specific interface:

`sudo networkctl forcerenew {{interface}}`
