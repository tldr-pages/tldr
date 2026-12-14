# networkctl renew

> Renew dynamic configurations (e.g. IP addresses received from a DHCP server).
> See also: `networkctl forcerenew`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html#renew%20DEVICE%E2%80%A6>.

- Renew dynamic configurations for a network device by its name:

`sudo networkctl renew {{interface}}`

- Renew dynamic configurations for a network device by its index number:

`sudo networkctl renew {{interface_index}}`

- Renew dynamic configurations for multiple network devices:

`sudo networkctl renew {{interface1 interface2 ...}}`
