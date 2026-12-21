# networkctl lldp

> Show discovered LLDP (Link Layer Discovery Protocol) neighbors reported by `systemd-networkd`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html>.

- Show LLDP neighbors received on all interfaces:

`networkctl lldp`

- Show LLDP neighbors received on specific interfaces:

`networkctl lldp {{eth0}} {{eth1}}`

- Show LLDP neighbors as JSON:

`networkctl lldp --json=short`
