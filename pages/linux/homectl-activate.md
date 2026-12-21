# homectl activate

> Activate one or all home directories managed by `systemd-homed`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/homectl.html>.

- Activate the home directory of a specific user:

`sudo homectl activate {{username}}`

- Activate all home directories that are currently inactive:

`sudo homectl activate --all`

- Deactivate the home directory of a specific user:

`sudo homectl deactivate {{username}}`

- Deactivate all home directories that are currently active:

`sudo homectl deactivate --all`
