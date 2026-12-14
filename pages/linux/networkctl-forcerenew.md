# networkctl forcerenew

> Send a FORCERENEW message to all connected clients, triggering DHCP reconfiguration.
> See also: `networkctl renew`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html#forcerenew%20DEVICE%E2%80%A6>.

- Send a FORCERENEW message to all connected clients on a network device by its name:

`sudo networkctl forcerenew {{interface}}`

- Send a FORCERENEW message to all connected clients on a network device by its index number:

`sudo networkctl forcerenew {{interface_index}}`

- Send a FORCERENEW message to all connected clients on multiple network devices:

`sudo networkctl forcerenew {{interface1 interface2 ...}}`
