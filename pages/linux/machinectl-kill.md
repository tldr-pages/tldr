# machinectl kill

> Send a signal to one or more processes of a virtual machine or container managed by systemd-machined.
> See also: `machinectl`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/machinectl.html>.

- Send the default signal (SIGTERM) to all processes of a machine:

`sudo machinectl kill {{machine_name}}`

- Send a specific signal to the processes of a machine:

`sudo machinectl kill --signal {{SIGKILL}} {{machine_name}}`

- Send a signal only to a specific process of the machine:

`sudo machinectl kill --kill-whom {{leader}} {{machine_name}}`
