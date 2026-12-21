# machinectl copy-to

> Copy files or directories from the host into a virtual machine or container.
> See also: `machinectl copy-from`, `machinectl`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/machinectl.html>.

- Copy a file from the host into the machine's file system:

`sudo machinectl copy-to {{machine_name}} {{path/to/source}} {{path/to/destination}}`
