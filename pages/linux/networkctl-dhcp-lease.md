# networkctl dhcp-lease

> Show the DHCP leases granted to a network interface by `systemd-networkd`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html>.

- Show the DHCPv4/DHCPv6 leases of a specific interface:

`networkctl dhcp-lease {{eth0}}`

- Show the DHCP leases of all interfaces carrying a lease:

`networkctl dhcp-lease`
