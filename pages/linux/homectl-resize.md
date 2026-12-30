# homectl resize

> Change the disk space assigned to a home directory.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/homectl.html>.

- Change the disk space assigned to a home directory to 100 GiB:

`sudo homectl resize {{username}} 100G`

- Grow a home directory to the maximum possible size:

`sudo homectl resize {{username}} max`

- Shrink a home directory to the minimum possible size:

`sudo homectl resize {{username}} min`

- Change the disk space assigned to a home directory on a remote host:

`sudo homectl resize {{username}} 100G --host {{user@hostname}}`

- Change the disk space assigned to a home directory in a local container:

`sudo homectl resize {{username}} 100G --machine {{container}}`
