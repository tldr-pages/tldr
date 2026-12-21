# systemd-analyze syscall-filter

> List the system call groups defined by systemd and the system call filters attached to services.
> See also: `systemd-analyze`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html>.

- List all known system call groups with their members:

`systemd-analyze syscall-filter`

- Show the system calls contained in a specific group:

`systemd-analyze syscall-filter {{@network-io}}`

- Show the effective system call filter of a specific service:

`systemd-analyze syscall-filter {{nginx.service}}`
