# networkctl reconfigure

> Reconfigure network interfaces.
> Note: This does not reload `.netdev` or `.network` configuration files; run `networkctl reload` first after editing them.
> See also: `networkctl reload`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html#reconfigure%20DEVICE%E2%80%A6>.

- Reconfigure a network interface by its name:

`sudo networkctl reconfigure {{interface}}`

- Reconfigure a network interface by its index number:

`sudo networkctl reconfigure {{interface_index}}`

- Reconfigure multiple network interfaces:

`sudo networkctl reconfigure {{interface1 interface2 ...}}`
