# machinectl status

> Show runtime status and recent log entries for virtual machines and containers.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/machinectl.html#status%20NAME%E2%80%A6>.

- Show the status of a machine:

`machinectl status {{machine_name}}`

- Show the status of multiple machines:

`machinectl status {{machine_name1 machine_name2}}`

- Show the status with a specific number of recent log lines:

`machinectl status {{machine_name}} --lines={{number_of_lines}}`

- Show the status with journal entries in a specific format:

`machinectl status {{machine_name}} --output={{short|verbose|json}}`

- Show the status of a machine on a remote host:

`machinectl status {{machine_name}} --host {{user@hostname}}`
