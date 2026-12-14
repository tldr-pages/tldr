# networkctl dhcp-lease

> Show the DHCPv4 lease acquired by a network interface.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html#dhcp-lease%20INTERFACE%20CODE%3AFORMAT%20%E2%80%A6>.

- Show the DHCP message header and all options of the lease for an interface:

`networkctl dhcp-lease {{interface}}`

- Show specific DHCP option codes (e.g. `3` for router, `6` for DNS, and `51` for lease time):

`networkctl dhcp-lease {{interface}} {{3 6 51}}`

- Show an option code using a custom formatter:

`networkctl dhcp-lease {{interface}} {{42}}:{{address|hex|string|time|...}}`

- Do not ellipsize the output:

`networkctl dhcp-lease {{interface}} {{[-l|--full]}}`

- Print output without the legend (column headers and footer):

`networkctl dhcp-lease {{interface}} --no-legend`

- Do not pipe output into a pager:

`networkctl dhcp-lease {{interface}} --no-pager`

- Output the entire DHCP message in JSON format (option codes are ignored):

`networkctl dhcp-lease {{interface}} --json {{short|pretty|off}}`
