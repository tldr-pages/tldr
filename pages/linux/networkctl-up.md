# networkctl up

> Bring network devices up.
> See also: `networkctl down`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html#up%20DEVICE%E2%80%A6>.

- Bring a network device up by its name:

`sudo networkctl up {{interface}}`

- Bring a network device up by its index number:

`sudo networkctl up {{interface_index}}`

- Bring multiple network devices up:

`sudo networkctl up {{interface1 interface2 ...}}`
