# busctl status

> Show process information and credentials for a D-Bus service, process, or bus owner.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/busctl.html>.

- Show information for the owner of the system bus:

`busctl status`

- Show credentials for a specific service:

`busctl status {{service}}`

- Show credentials for a process by PID:

`busctl status {{pid}}`

- Query the user bus instead of the system bus:

`busctl status {{service}} --user`

- Skip augmenting credentials with data from `/proc/`:

`busctl status {{service}} --augment-creds no`

- Print output without a pager:

`busctl status {{service}} --no-pager`

- Check a service on a remote host over SSH:

`busctl status {{service}} {{[-H|--host]}} {{user@hostname}}`
