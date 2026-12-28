# resolvectl show-server-state

> Show detailed state information for each configured DNS server.
> Note: `systemd-resolved.service` must be running.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html>.

- Show detailed state information for all configured DNS servers:

`resolvectl show-server-state`

- Show server state information in JSON format:

`resolvectl --json {{pretty|short|off}} show-server-state`
