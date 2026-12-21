# homectl update

> Change the properties of a user account and its home directory managed by `systemd-homed`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/homectl.html>.

- Change the password of a specific user:

`sudo homectl update {{username}} --password`

- Change the disk space assigned to a specific user's home directory:

`sudo homectl update {{username}} --disk-size {{50G}}`

- Add an SSH public key to a specific user's account:

`sudo homectl update {{username}} --ssh-authorized-keys {{path/to/id_ed25519.pub}}`

- Change the storage type used by a specific user's home directory:

`sudo homectl update {{username}} --storage {{luks}}`
