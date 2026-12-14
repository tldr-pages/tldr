# networkctl list

> List existing links and their status.
> See also: `networkctl status`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html#list%20PATTERN%E2%80%A6>.

- List all existing network links with their status:

`networkctl list`

- List links matching a specific interface name or index:

`networkctl list {{interface}}`

- List links matching a `glob` pattern:

`networkctl list '{{eth*}}'`

- Do not ellipsize the output:

`networkctl list {{[-l|--full]}}`

- Print output without the legend (column headers and footer):

`networkctl list --no-legend`

- Do not pipe output into a pager:

`networkctl list --no-pager`

- Output the link list in JSON format:

`networkctl list --json {{short|pretty|off}}`
