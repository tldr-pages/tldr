# homectl list

> List home directories managed by systemd-homed.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/homectl.html>.

- List all home directories:

`homectl list`

- List all home directories (the default command, with no subcommand):

`homectl`

- List home directories without printing the legend:

`homectl list --no-legend`

- List home directories on a remote host:

`homectl list --host {{user@hostname}}`

- List home directories in a local container:

`homectl list --machine {{container}}`
