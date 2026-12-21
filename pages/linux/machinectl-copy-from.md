# machinectl copy-from

> Copy files or directories from a virtual machine or container back to the host.
> See also: `machinectl copy-to`, `machinectl`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/machinectl.html>.

- Copy a file from the machine's file system to the host:

`sudo machinectl copy-from {{machine_name}} {{path/to/source}} {{path/to/destination}}`
