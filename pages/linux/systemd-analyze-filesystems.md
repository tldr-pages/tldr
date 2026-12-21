# systemd-analyze filesystems

> List the system call filter groups for filesystem-related system calls..
> See also: `systemd-analyze`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html>.

- List all filesystem syscall groups with their members::

``systemd-analyze filesystems``

- Show the system calls of a specific group::

``systemd-analyze filesystems {{@basic-api}}``
