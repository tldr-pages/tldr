# machinectl terminate

> Terminate one or more running virtual machines or containers managed by systemd-machined, killing all of their processes.
> See also: `machinectl`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/machinectl.html>.

- Terminate a machine:

`sudo machinectl terminate {{machine_name}}`

- Terminate several machines at once:

`sudo machinectl terminate {{machine1 machine2 ...}}`
