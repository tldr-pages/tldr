# machinectl login

> Open an interactive terminal login session in a container or on the local host.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/machinectl.html#login%20%5BNAME%5D>.

- Open a login session in a container:

`sudo machinectl login {{machine_name}}`

- Open a login session on the local host:

`machinectl login`

- Open a login session on the local host explicitly:

`machinectl login .host`

- Open a login session in a container on a remote host:

`machinectl login {{machine_name}} --host {{user@hostname}}`

- Open a login session without printing additional information:

`sudo machinectl login {{machine_name}} --quiet`
