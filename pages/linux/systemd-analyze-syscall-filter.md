# systemd-analyze syscall-filter

> List systemd's named system call filter sets and their contents.
> These sets can be used with `SystemCallFilter=` in unit files.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html>.

- List all system call filter sets:

`systemd-analyze syscall-filter`

- Show the system calls in a named set:

`systemd-analyze syscall-filter @{{system-service}}`
