# homectl inspect

> Show the details of a user account and its home directory managed by `systemd-homed`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/homectl.html>.

- Inspect the home directory of a specific user:

`homectl inspect {{username}}`

- Inspect a home directory image directly instead of a registered user:

`homectl inspect --image {{path/to/home.luks}}`
