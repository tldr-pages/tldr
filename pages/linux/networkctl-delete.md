# networkctl delete

> Delete virtual network devices (e.g. netdevs, VLANs) created by systemd-networkd.
> See also: `networkctl`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html>.

- Delete a virtual network device:

`sudo networkctl delete {{interface}}`

- Delete several virtual network devices at once:

`sudo networkctl delete {{interface1 interface2 ...}}`
