# networkctl status

> Show the status of network links managed by `systemd-networkd`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html>.

- Show the status of all network links:

`networkctl status`

- Show the status of a specific network interface (e.g. `eth0`):

`networkctl status {{interface}}`

- Show the status of all interfaces matching a `glob` pattern (e.g. `en*`):

`networkctl status {{interface_pattern}}`

- Show all addresses without abbreviating the output:

`networkctl status {{[-a|--all]}}`

- Display full, non-truncated output without a pager:

`networkctl status --no-pager --full`
