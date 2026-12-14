# networkctl lldp

> Show discovered LLDP (Link Layer Discovery Protocol) neighbors.
> Note: `LLDP=` must be enabled for the interface in its `.network` configuration file.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html#lldp%20PATTERN%E2%80%A6>.

- Show discovered LLDP neighbors on all interfaces:

`networkctl lldp`

- Show discovered LLDP neighbors on specific interfaces:

`networkctl lldp {{interface1 interface2 ...}}`

- Show discovered LLDP neighbors for interfaces matching a `glob` pattern:

`networkctl lldp '{{eth*}}'`

- Show all capability flags in the legend:

`networkctl lldp {{[-a|--all]}}`

- Do not ellipsize the output:

`networkctl lldp {{[-l|--full]}}`

- Print output without the legend (column headers and footer):

`networkctl lldp --no-legend`

- Do not pipe output into a pager:

`networkctl lldp --no-pager`

- Output discovered LLDP neighbors in JSON format:

`networkctl lldp --json {{short|pretty|off}}`
