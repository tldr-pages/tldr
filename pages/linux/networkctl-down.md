# networkctl down

> Bring network devices down.
> See also: `networkctl up`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html#down%20DEVICE%E2%80%A6>.

- Bring a network device down by its name:

`sudo networkctl down {{interface}}`

- Bring a network device down by its index number:

`sudo networkctl down {{interface_index}}`

- Bring multiple network devices down:

`sudo networkctl down {{interface1 interface2 ...}}`
