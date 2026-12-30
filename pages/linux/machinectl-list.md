# machinectl list

> List running virtual machines and containers.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/machinectl.html#list>.

- List running machines:

`machinectl list`

- List all machines, including the host machine:

`machinectl list --all`

- List machines without truncating long entries:

`machinectl list --full`

- Show all IP addresses of each machine:

`machinectl list --max-addresses=all`

- List machines on a remote host:

`machinectl list --host {{user@hostname}}`
