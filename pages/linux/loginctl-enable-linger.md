# loginctl enable-linger

> Let a user's services keep running after they log out, and start them at boot.
> See also: `loginctl disable-linger`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/loginctl.html#enable-linger%20%5BUSER%E2%80%A6%5D>.

- Enable lingering for the current user:

`loginctl enable-linger`

- Enable lingering for a specific user:

`sudo loginctl enable-linger {{username}}`

- Check if lingering is enabled for a user:

`loginctl show-user {{username}} {{[-p|--property]}} Linger`
