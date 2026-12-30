# machinectl start

> Start a container as a system service.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/machinectl.html#start%20NAME%E2%80%A6>.

- Start a container:

`sudo machinectl start {{machine_name}}`

- Start multiple machines:

`sudo machinectl start {{machine_name1 machine_name2}}`

- Start a virtual machine image with `systemd-vmspawn` instead of `systemd-nspawn`:

`sudo machinectl start {{machine_name}} --runner=vmspawn`

- Start a machine on a remote host:

`sudo machinectl start {{machine_name}} --host {{user@hostname}}`

- Start a machine without printing additional information:

`sudo machinectl start {{machine_name}} --quiet`
