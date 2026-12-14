# networkctl delete

> Delete virtual network devices (netdevs).
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html#delete%20DEVICE%E2%80%A6>.

- Delete a virtual network device by its name:

`sudo networkctl delete {{interface}}`

- Delete a virtual network device by its index number:

`sudo networkctl delete {{interface_index}}`

- Delete multiple virtual network devices:

`sudo networkctl delete {{interface1 interface2 ...}}`
