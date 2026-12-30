# steamos-mount

> Mount all SteamOS filesystems from a device's partitions onto a mount point.
> Note: On newer SteamOS releases this command is an alias of `holo-mount`.
> More information: <https://gitlab.com/users/evlaV/projects>.

- Mount the inactive ("other") partition set from a device onto a mount point:

`sudo steamos-mount {{/dev/sdX}} {{path/to/mount_point}}`

- Mount the currently running ("self") partition set:

`sudo steamos-mount -o partset=self {{/dev/sdX}} {{path/to/mount_point}}`

- Mount without the ESP partition:

`sudo steamos-mount -o noesp {{/dev/sdX}} {{path/to/mount_point}}`

- Unmount all filesystems mounted under a mount point:

`sudo steamos-mount -u {{path/to/mount_point}}`

- Display help:

`steamos-mount --help`
